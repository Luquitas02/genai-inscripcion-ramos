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
ANCHO_PULGADAS = 0.9 * 268.88 / 72.27   # el .tex la incluye con width=0.9\columnwidth


def main():
    h = json.load(open(HISTORIAL, encoding="utf-8"))
    tr = [(x["step"], x["loss"]) for x in h if "loss" in x]
    # el historial repite la última validación (paso 322): una por paso
    ev = sorted({x["step"]: x["eval_loss"] for x in h if "eval_loss" in x}.items())

    # promedio móvil centrado de 11 pasos, en escala log (media geométrica), para leer la tendencia
    import math
    k = 5
    media = [(tr[i][0], math.exp(sum(math.log(v) for _, v in tr[max(0, i - k):i + k + 1])
                                 / len(tr[max(0, i - k):i + k + 1]))) for i in range(len(tr))]

    # tamaño final en el documento (0,9 del ancho de columna de 268,9 pt), así las letras se
    # imprimen al tamaño escrito aquí, cerca del texto de 8 pt
    plt.rcParams.update({"font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5,
                         "ytick.labelsize": 6.5, "legend.fontsize": 6.5})
    tinta, tenue, grilla = "#333333", "#6b6b6b", "#e3e3e3"
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, 1.55), dpi=300)
    ax.plot(*zip(*tr), lw=0.5, color="#1f5aa6", alpha=0.3, label="entrenamiento, por paso")
    ax.plot(*zip(*media), lw=1.2, color="#1f5aa6", label="entrenamiento, media de 11 pasos")
    ax.plot(*zip(*ev), lw=1.2, marker="o", ms=3.2, mec="white", mew=0.6, color="#d0632a",
            label="validación (143 pares)")
    # fin de la época 1: línea fina continua que no cruza la leyenda
    ax.vlines(PASOS_POR_EPOCA, 5e-5, 0.05, color="#a0a0a0", lw=0.6)
    ax.text(PASOS_POR_EPOCA + 3, 6e-5, "fin de la época 1", fontsize=6, color=tenue, va="bottom")
    # valores finales al extremo derecho, en tinta de texto
    ax.annotate(f"{ev[-1][1]:.3f}".replace(".", ","), (ev[-1][0], ev[-1][1]), xytext=(4, 0),
                textcoords="offset points", va="center", fontsize=6.5, color=tinta)
    ax.annotate(f"{media[-1][1]:.3f}".replace(".", ","), (media[-1][0], media[-1][1]),
                xytext=(4, 0), textcoords="offset points", va="center", fontsize=6.5, color=tinta)

    ax.set_yscale("log")
    marcas = [0.0001, 0.001, 0.01, 0.1, 1]
    ax.yaxis.set_major_locator(FixedLocator(marcas))
    ax.yaxis.set_major_formatter(FixedFormatter([f"{m:g}".replace(".", ",") for m in marcas]))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylim(5e-5, 1.2)
    ax.set_xlim(0, 345)
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.set_xlabel("paso de entrenamiento", color=tinta)
    ax.set_ylabel("pérdida (escala log)", color=tinta)
    ax.tick_params(colors=tenue, labelcolor=tinta, width=0.5, length=2.5)
    ax.grid(axis="y", color=grilla, lw=0.5)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_linewidth(0.5)
    ax.spines[["left", "bottom"]].set_color(tenue)
    ax.legend(frameon=False, loc="upper right", handlelength=1.8, borderaxespad=0.2,
              labelcolor=tinta)
    fig.tight_layout(pad=0.3)
    fig.savefig(SALIDA)
    print(f"{len(tr)} puntos de entrenamiento, {len(ev)} de validación -> {SALIDA.relative_to(RAIZ)}")
    print("validación:", ", ".join(f"{p}: {v:.4f}" for p, v in ev))


if __name__ == "__main__":
    main()
