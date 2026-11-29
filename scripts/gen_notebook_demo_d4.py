# -*- coding: utf-8 -*-
"""
Genera `demo_d4_colab.ipynb`: el notebook del video del D4.

Carga Phi una vez con el adaptador publicado en Hugging Face (revisión fija, sha256 comprobado)
y corre `scripts/demo_d4.py`: la misma entrada con el Intérprete base y con el ajustado, el caso
de falla y una pregunta escrita en el momento. Las celdas 1 a 3 se corren antes de grabar.

    python scripts/gen_notebook_demo_d4.py
"""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SALIDA = BASE / "demo_d4_colab.ipynb"
REPO = "https://github.com/Luquitas02/genai-inscripcion-ramos"
COMMIT = "d5ffe78"          # trae scripts/demo_d4.py en partes y las trazas de la prueba sellada
REPO_HF = "Lss02/phi35-mini-interprete-inscripcion-lora"
REVISION = "99262ad193b13a1736601dcb48716e05b033bf63"
SHA_ADAPTADOR = "2a88dfd091660d2e036e70fd1fb10aa20af21c285898cf8758b26b57be55c052"


def md(t):
    return {"cell_type": "markdown", "metadata": {}, "source": t.splitlines(True)}


def code(t):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": t.splitlines(True)}


CELDAS = [
    md("""# Demostración del Deliverable 4 · Intérprete ajustado con QLoRA

Un solo Phi-3.5-mini en 4 bits con el adaptador de Hugging Face encima. Con el adaptador apagado
el Intérprete es el base (sistema del D3), encendido es el ajustado (sistema del D4). El
Resolvedor y el Verificador siempre corren con la base.

Las partes 1 y 2 corren la **misma entrada** con los dos Intérpretes, y la parte 3 muestra un caso
donde el D4 falla. Cada salida del modelo se compara con la traza de la prueba sellada. Con
generación greedy, cada una debe decir `= guardada`. La parte 4 es una pregunta escrita en el
momento.

Las celdas 1 a 3 preparan el entorno. Clonan el repositorio en un commit fijo, corren las
autopruebas y cargan Phi con el adaptador, después de comprobar su sha256.
"""),
    code(f"""# 1 · repositorio y dependencias
COMMIT = '{COMMIT}'
REPO_HF = '{REPO_HF}'
REVISION = '{REVISION}'
SHA_ADAPTADOR = '{SHA_ADAPTADOR}'

%cd /content
!nvidia-smi -L
!pip -q install transformers==5.17.0 accelerate==1.14.0 bitsandbytes==0.50.2 peft==0.21.2
!rm -rf /content/proyecto && git clone -q {REPO} /content/proyecto
import subprocess
subprocess.run(['git', '-C', '/content/proyecto', 'checkout', '-q', COMMIT], check=True)
!git -C /content/proyecto log -1 --format='commit %h  %ad  %s'
import torch; print('cuda:', torch.cuda.is_available())"""),
    code("""# 2 · autopruebas: la demo reproduce las trazas guardadas sin usar la GPU
import sys, os
os.chdir('/content/proyecto/scripts')
sys.path.insert(0, '/content/proyecto/scripts')
for args in (['demo_d4.py', '--pruebas'], ['runner_d3.py', '--pruebas'], ['modelo_d4.py']):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    print(f'[{"OK  " if r.returncode == 0 else "FALLA"}] {args[0]:14}',
          (r.stdout.strip().splitlines() or ['(sin salida)'])[-1])"""),
    code("""# 3 · Phi y el adaptador de Hugging Face (unos 5 minutos)
import hashlib
from huggingface_hub import hf_hub_download
bajado = hf_hub_download(REPO_HF, 'adapter_model.safetensors', revision=REVISION)
assert hashlib.sha256(open(bajado, 'rb').read()).hexdigest() == SHA_ADAPTADOR, \\
    'el adaptador de Hugging Face no es el entrenado'
print('adaptador verificado:', REPO_HF, REVISION[:10])
import runner_d3, demo_d4
from modelo_d4 import ConAdaptador
base = runner_d3.cargar_modelo('microsoft/Phi-3.5-mini-instruct')
modelo = ConAdaptador(base, REPO_HF, etiqueta=f'A-lora-{REVISION[:7]}', revision=REVISION)
print('listo:', modelo.nombre)"""),
    md("""## Parte 1 · El Intérprete base (sistema del D3)

Redactado 1 de la prueba sellada. El estudiante pregunta por Contabilidad General y de Costos
"en este segundo semestre" y dice que está cursando Administración, su prerrequisito. Estamos en
2026-2, así que "este segundo semestre" es el semestre **actual**.

Respuesta correcta: **no**, porque Administración todavía no está aprobada (regla 580321).

Mirar la línea 2. El Intérprete base copia bien la frase, pero la clasifica como `proximo`. Con ese
período el motor de reglas supone que Administración ya estará aprobada y responde `condicional`.
"""),
    code("""# 4a · Intérprete base
demo_d4.parte(modelo, 0);"""),
    md("""## Parte 2 · El Intérprete ajustado (sistema del D4), la misma entrada

La misma pregunta y el mismo historial, ahora con el adaptador QLoRA encendido. Solo cambia el
Intérprete. El Resolvedor, el Verificador y el motor de reglas son los mismos de la parte 1.

En la línea 2, el Intérprete ajustado clasifica "en este segundo semestre" como `actual`. El resto
del camino es igual y la decisión pasa a **no / 580321**, la correcta.

Este es el error que se buscó corregir. En la prueba sellada, el D4 gana 26 casos sobre el D3 y
pierde 1 (224 contra 199 de 239).
"""),
    code("""# 4b · Intérprete ajustado
demo_d4.parte(modelo, 1);"""),
    md("""## Parte 3 · Un caso donde el D4 falla

Redactado 18: "estoy cursando calculo 2, ¿podré tomar calculo 3 el próximo semestre?". La
respuesta correcta es **condicional**, porque depende de aprobar Cálculo II.

El Intérprete ajustado lee bien el ramo y el período (línea 2), y el Resolvedor elige Cálculo III.
El error lo comete el Verificador, que en la línea 5 rechaza el ramo, aunque estaba bien. El rechazo
vuelve al Intérprete, que cambia la consulta a "calculo 2". El sistema termina respondiendo sobre
Cálculo II (**no**, ya la está cursando).

El ajuste mejoró al Intérprete, pero no protege al sistema de los errores de otro agente.
"""),
    code("""# 4c · caso de falla
demo_d4.parte(modelo, 2);"""),
    md("""## Comprobación

Cada salida del modelo de las tres partes se comparó con la traza guardada de la prueba sellada.
Si todas dicen `= guardada`, lo que se vio en el video es lo que se midió en la prueba.
"""),
    code("""# 4d · resultado
demo_d4.resumen();"""),
    md("""## Parte 4 · Una pregunta escrita en el momento

Una pregunta que no está en ningún conjunto de datos, sobre el historial del redactado 1 (el
estudiante cursa Administración). Corre primero con el Intérprete base y después con el
ajustado. Como no tiene etiqueta, se muestra la decisión de cada uno, sin marcar acierto.
"""),
    code("""# 5 · pregunta en vivo
PREGUNTA = 'hola, ando con administración, ¿alcanzo a meter marketing todavía este semestre?'
demo_d4.en_vivo(modelo, PREGUNTA);"""),
    code("""# 6 · descarga la traza de la pregunta en vivo
from google.colab import files
files.download('/content/proyecto/trazas/en_vivo_d4.jsonl')"""),
]


def main():
    nb = {"cells": CELDAS, "metadata": {"accelerator": "GPU", "colab": {"gpuType": "T4"},
                                        "kernelspec": {"name": "python3", "display_name": "Python 3"}},
          "nbformat": 4, "nbformat_minor": 5}
    SALIDA.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(CELDAS)} celdas -> {SALIDA.name} · commit {COMMIT}")


if __name__ == "__main__":
    main()
