# -*- coding: utf-8 -*-
"""
Curvas de pérdida del entrenamiento del D4 para el documento, con el eje vertical en escala
logarítmica. En escala lineal la pérdida cae de 0,68 a menos de 0,05 en unos 10 pasos y el resto
de la curva, incluida la validación, queda plano.

Lee `resultados/entrenamiento_d4/entrenamiento/historial.json` (el historial que guardó
`entrenar_d4.py`) y escribe `poster/curvas_d4.png`. No cambia ningún dato.

    python scripts/curvas_d4.py
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

RAIZ = Path(__file__).resolve().parent.parent
HISTORIAL = RAIZ / "resultados" / "entrenamiento_d4" / "entrenamiento" / "historial.json"
SALIDA = RAIZ / "poster" / "curvas_d4.png"
PASOS_POR_EPOCA = 161


def main():
    h = json.load(open(HISTORIAL, encoding="utf-8"))
    tr = [(x["step"], x["loss"]) for x in h if "loss" in x]
    ev = [(x["step"], x["eval_loss"]) for x in h if "eval_loss" in x]

    # promedio móvil centrado de 11 pasos, en escala log (media geométrica), para leer la tendencia
    import math
    k = 5
    media = [(tr[i][0], math.exp(sum(math.log(v) for _, v in tr[max(0, i - k):i + k + 1])
                                 / len(tr[max(0, i - k):i + k + 1]))) for i in range(len(tr))]

    fig, ax = plt.subplots(figsize=(4.2, 2.3), dpi=200)
    ax.plot(*zip(*tr), lw=0.5, color="#1f5aa6", alpha=0.3, label="entrenamiento, por paso")
    ax.plot(*zip(*media), lw=1.3, color="#1f5aa6", label="entrenamiento, media de 11 pasos")
    ax.plot(*zip(*ev), lw=1.6, marker="o", ms=3, color="#d0632a", label="validación (cada 23 pasos)")
    ax.axvline(PASOS_POR_EPOCA, color="#9a9a9a", lw=0.7, ls=(0, (3, 3)))
    ax.text(PASOS_POR_EPOCA + 3, 6e-5, "fin de la época 1", fontsize=6.5, color="#5a5a5a", va="bottom")

    ax.set_yscale("log")
    marcas = [0.0001, 0.001, 0.01, 0.1, 1]
    ax.yaxis.set_major_locator(FixedLocator(marcas))
    ax.yaxis.set_major_formatter(FixedFormatter([f"{m:g}".replace(".", ",") for m in marcas]))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylim(5e-5, 1.2)
    ax.set_xlim(0, 330)
    ax.set_xlabel("paso", fontsize=8)
    ax.set_ylabel("pérdida (escala log)", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.grid(axis="y", color="#e6e6e6", lw=0.5)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=6.5, loc="upper right")
    fig.tight_layout()
    fig.savefig(SALIDA)
    print(f"{len(tr)} puntos de entrenamiento, {len(ev)} de validación -> {SALIDA.relative_to(RAIZ)}")
    print("validación:", ", ".join(f"{p}: {v:.4f}" for p, v in ev))


if __name__ == "__main__":
    main()
