# -*- coding: utf-8 -*-
"""
La demostración del video del Deliverable 4.

Corre en vivo, con Phi y el adaptador de Hugging Face, dos casos de la prueba sellada y muestra
cada mensaje entre agentes y herramientas. Un solo Phi cargado: con el adaptador apagado es el
Intérprete base (el sistema del D3), con el adaptador encendido es el ajustado (el D4). Cada
salida del modelo se compara con la traza guardada de la prueba sellada en
`resultados/prueba_d4/agentes/`: con generación greedy y los mismos prompts tiene que salir
igual, y la marca `= guardada` lo muestra mensaje por mensaje.

Los casos salen de reglas fijas, no se eligieron por cómo se ven:
  1. el primer redactado, en orden de id_d4, que el D3 falla y el D4 acierta (redactado 1).
     Se corre con el Intérprete base y después con el ajustado, la misma entrada.
  2. el caso de falla del documento, el primer redactado que el D4 falla (redactado 18).

    import demo_d4; demo_d4.video(modelo)          # en Colab, modelo = ConAdaptador(...)
    demo_d4.en_vivo(modelo, "¿...?")               # una pregunta escrita en el momento, base y ajustado
    python demo_d4.py --pruebas                     # sin GPU: reproduce las trazas guardadas
"""

import json
import sys
import tempfile
from pathlib import Path

import orquestador as O
import ver_traza as V
from verificador import Verificador

RAIZ = Path(__file__).resolve().parent.parent
CASOS_ARCHIVO = RAIZ / "datos" / "prueba_d4" / "redactados.jsonl"
AGENTES = RAIZ / "resultados" / "prueba_d4" / "agentes"
TRAZA = {False: AGENTES / "agentes__Phi-3.5-mini-instruct__completo__d4_redactados.traza.jsonl",
         True: AGENTES / "agentes__Phi-3.5-mini-instruct+A-lora-99262ad__completo__d4_redactados.traza.jsonl"}
# (redactado, con qué Intérprete se corre, título)
CORRIDAS = [
    (1, False, "misma entrada, Intérprete BASE (el sistema del D3)"),
    (1, True, "misma entrada, Intérprete AJUSTADO (el sistema del D4)"),
    (18, True, "caso de falla del D4: un rechazo equivocado del Verificador arrastra al Intérprete"),
]


def _casos():
    return [json.loads(l) for l in open(CASOS_ARCHIVO, encoding="utf-8")]


def _marcas(vivos, guardados):
    """`= guardada` si la salida del modelo es la misma de la prueba sellada."""
    marcas = []
    for k, m in enumerate(vivos):
        if not m.get("crudo"):
            marcas.append("")
            continue
        g = guardados[k] if k < len(guardados) else {}
        marcas.append("= guardada" if g.get("crudo") == m["crudo"] else "≠ guardada")
    return marcas


def _poner(modelo, ajustado):
    if hasattr(modelo, "usar_adaptador"):
        modelo.usar_adaptador = ajustado


def correr(modelo, i, ajustado, titulo, v, casos, prompts):
    _poner(modelo, ajustado)
    caso = dict(casos[i], id=str(i))
    print("=" * 110)
    print(f"{titulo}  ·  redactado {i}")
    print("=" * 110)
    fila, mensajes = O.correr_caso(modelo, caso, v, "completo", prompts)
    marcas = _marcas(mensajes, V.leer(TRAZA[ajustado], i))
    V.imprimir(mensajes, marcas=marcas)
    esp, pred = caso["respuesta"], fila["prediccion"]
    print(f"\n    esperado: {esp['decision']} / {esp['regla']}   ·   sistema: "
          f"{pred['decision']} / {pred['regla']}   ·   "
          f"{'ACIERTA' if fila['acierto_conjunto'] else 'FALLA'}   ·   "
          f"{fila['llamadas']} llamadas, {fila['segundos_total']:.1f} s\n")
    return marcas


_MARCAS = {}   # parte -> marcas, para el resumen del final del video


def parte(modelo, k):
    """Corre la corrida k de CORRIDAS (0 base, 1 ajustado, 2 falla). Una celda por parte en el
    notebook, para que cada una lleve su texto explicativo antes."""
    i, ajustado, titulo = CORRIDAS[k]
    marcas = correr(modelo, i, ajustado, titulo, Verificador(), _casos(), O.cargar_prompts("completo"))
    _MARCAS[k] = [m for m in marcas if m]
    _poner(modelo, True)
    return _MARCAS[k]


def resumen():
    """Cuántas salidas del modelo, de las partes corridas, son iguales a la prueba sellada."""
    todas = [m for k in sorted(_MARCAS) for m in _MARCAS[k]]
    iguales = sum(m == "= guardada" for m in todas)
    faltan = [k for k in range(len(CORRIDAS)) if k not in _MARCAS]
    print(f"{iguales} de {len(todas)} salidas del modelo iguales a la prueba sellada"
          + (f"  (faltan las partes {faltan})" if faltan else ""))
    return iguales == len(todas) and not faltan


def video(modelo):
    _MARCAS.clear()
    for k in range(len(CORRIDAS)):
        parte(modelo, k)
    return resumen()


def en_vivo(modelo, pregunta, historial_de=1, destino=RAIZ):
    """Una pregunta escrita en el momento, sobre el historial de un redactado de la prueba,
    primero con el Intérprete base y después con el ajustado. No hay etiqueta para esa
    pregunta, así que se muestra la decisión sin marcar acierto ni falla.

    Las dos trazas quedan en `trazas/en_vivo_d4.jsonl` (caso `base` y `ajustado`) para versionar
    lo que muestra el video. Cada llamada las reemplaza."""
    casos = _casos()
    nombres = {cod: n for cod, n, _ in O.CATALOGO}
    print("=" * 110)
    print(f"pregunta escrita en el momento  ·  historial del redactado {historial_de}")
    print("=" * 110)
    for estado in ("aprobada", "inscrita", "reprobada"):
        ramos = [nombres.get(c, c) for c, e in casos[historial_de]["historial"].items() if e == estado]
        if ramos:
            print(f"    {estado}s: {', '.join(ramos)}")
    lineas, filas = [], {}
    for ajustado, etiqueta in ((False, "base"), (True, "ajustado")):
        _poner(modelo, ajustado)
        caso = dict(casos[historial_de], id=etiqueta, pregunta_prosa=pregunta)
        print(f"\n--- Intérprete {etiqueta.upper()} " + "-" * 80)
        fila, mensajes = O.correr_caso(modelo, caso, Verificador(), "completo",
                                       O.cargar_prompts("completo"))
        V.imprimir(mensajes)
        pred = fila["prediccion"]
        print(f"\n    sistema: {pred['decision']} / {pred['regla']}   ·   "
              f"{fila['llamadas']} llamadas, {fila['segundos_total']:.1f} s")
        lineas += [dict({"caso": etiqueta}, **m) for m in mensajes]
        filas[etiqueta] = fila
    _poner(modelo, True)
    destino = Path(destino) / "trazas"
    destino.mkdir(parents=True, exist_ok=True)
    with open(destino / "en_vivo_d4.jsonl", "w", encoding="utf-8") as f:
        for m in lineas:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")
    return filas


class ModeloRepetidor:
    """Devuelve, en orden, las salidas guardadas en la traza. Prueba la demo sin GPU."""

    nombre = "repetidor"

    def __init__(self, crudos):
        self.crudos = list(crudos)
        self.usar_adaptador = True

    def generar(self, mensajes):
        return self.crudos.pop(0), 0


def _pruebas():
    v, casos, prompts = Verificador(), _casos(), O.cargar_prompts("completo")
    ok = True
    for i, ajustado, titulo in CORRIDAS:
        crudos = [m["crudo"] for m in V.leer(TRAZA[ajustado], i) if m.get("crudo")]
        marcas = correr(ModeloRepetidor(crudos), i, ajustado, titulo, v, casos, prompts)
        ok &= bool(marcas) and all(m in ("", "= guardada") for m in marcas)
    # parte() y resumen(), como las corre el notebook, celda por celda
    _MARCAS.clear()
    for k, (i, ajustado, _) in enumerate(CORRIDAS):
        crudos = [m["crudo"] for m in V.leer(TRAZA[ajustado], i) if m.get("crudo")]
        parte(ModeloRepetidor(crudos), k)
    resumen_ok = resumen()
    print("parte() y resumen() reproducen las trazas" if resumen_ok
          else "[FALLA] parte() y resumen() no reproducen las trazas")
    ok &= resumen_ok
    # los casos siguen siendo los que dicen las reglas del encabezado
    a = {k: [json.loads(l) for l in open(str(t).replace(".traza.", ".raw."), encoding="utf-8")]
         for k, t in TRAZA.items()}
    orden = sorted(range(len(casos)), key=lambda i: casos[i]["id_d4"])
    gana = next(i for i in orden if a[True][i]["acierto_conjunto"] and not a[False][i]["acierto_conjunto"])
    falla = next(i for i in orden if not a[True][i]["acierto_conjunto"])
    reglas_ok = (gana, falla) == (1, 18)
    print("los casos son los de las reglas" if reglas_ok else f"[FALLA] reglas dan {gana} y {falla}")
    ok &= reglas_ok
    # en_vivo escribe las dos trazas
    with tempfile.TemporaryDirectory() as tmp:
        crudos = ([m["crudo"] for m in V.leer(TRAZA[False], 1) if m.get("crudo")]
                  + [m["crudo"] for m in V.leer(TRAZA[True], 1) if m.get("crudo")])
        en_vivo(ModeloRepetidor(crudos), casos[1]["pregunta_prosa"], 1, destino=tmp)
        escritos = [json.loads(l) for l in open(Path(tmp) / "trazas" / "en_vivo_d4.jsonl",
                                                encoding="utf-8")]
        guardar_ok = ([m["crudo"] for m in escritos if m.get("crudo")] == crudos
                      and {m["caso"] for m in escritos} == {"base", "ajustado"})
        print("en_vivo guarda sus dos trazas" if guardar_ok else "[FALLA] en_vivo no guarda sus trazas")
        ok &= guardar_ok
    print("TODO EN ORDEN" if ok else "[FALLA] la demo no reproduce las trazas guardadas")
    return 0 if ok else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--pruebas" in sys.argv:
        raise SystemExit(_pruebas())
    print(__doc__)
