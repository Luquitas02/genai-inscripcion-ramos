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
COMMIT = "22a0a50"          # trae scripts/demo_d4.py y las trazas de la prueba sellada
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

La celda 4 corre la **misma entrada** con los dos Intérpretes y después el caso de falla. Cada
salida del modelo se compara con la traza de la prueba sellada: con generación greedy debe decir
`= guardada`. La celda 5 hace lo mismo con una pregunta escrita en el momento.

**Antes de grabar:** *Entorno de ejecución* → *Cambiar tipo* → **T4 GPU**, y correr las celdas
1, 2 y 3 (unos 6 minutos). **Se graban las celdas 4 y 5.** Grabar a 1920x1080 para que se lea.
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
    code("""# 4 · DEMOSTRACIÓN: grabar esta celda
demo_d4.video(modelo)"""),
    code("""# 5 · una pregunta escrita en el momento, con el Intérprete base y con el ajustado (grabar).
# Usa el historial del redactado 1 (cursa Administración). No tiene etiqueta: se ve la decisión.
PREGUNTA = 'hola, ando con administración, ¿alcanzo a meter marketing todavía este semestre?'
demo_d4.en_vivo(modelo, PREGUNTA)"""),
    code("""# 6 · después de grabar: baja la traza de la pregunta en vivo (no se graba)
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
