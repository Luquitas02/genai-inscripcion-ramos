# -*- coding: utf-8 -*-
"""
Curvas de pérdida del entrenamiento del D4 para el documento técnico.

Dos líneas: la pérdida de entrenamiento suavizada (media geométrica móvil de 11 pasos, porque la
pérdida por paso es muy ruidosa) y la de validación, medida cada 23 pasos sobre los 143 pares de
validación. Eje vertical en escala logarítmica: en escala lineal la pérdida cae de 0,7 a menos de
0,05 en unos 10 pasos y el resto queda plano. Cada línea lleva su nombre y su valor final al
extremo derecho, en lugar de una leyenda aparte.

La figura se dibuja al tamaño con que entra en el documento (0,9 del ancho de columna, que mide
268,9 pt), así que las letras se imprimen a 8 pt, como el texto.

Lee `resultados/entrenamiento_d4/entrenamiento/historial.json` (lo guardó `entrenar_d4.py`) y
escribe `poster/curvas_d4.png`. No cambia ningún dato.

    python scripts/curvas_d4.py
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedFormatter, FixedLocator, NullLocator

RAIZ = Path(__file__).resolve().parent.parent
HISTORIAL = RAIZ / "resultados" / "entrenamiento_d4" / "entrenamiento" / "historial.json"
SALIDA = RAIZ / "poster" / "curvas_d4.png"
PASOS_POR_EPOCA = 161
ANCHO_PULGADAS = 0.9 * 268.88 / 72.27   # el .tex la incluye con width=0.9\columnwidth
ALTO_PULGADAS = 1.55
VENTANA = 11                            # pasos de la media móvil

AZUL, NARANJO = "#1f5aa6", "#d0632a"
TINTA, TENUE, GRILLA = "#333333", "#6b6b6b", "#e6e6e6"


def media_movil_geometrica(serie, ventana):
    k = ventana // 2
    salida = []
    for i in range(len(serie)):
        trozo = [v for _, v in serie[max(0, i - k):i + k + 1]]
        salida.append((serie[i][0], math.exp(sum(math.log(v) for v in trozo) / len(trozo))))
    return salida


def coma(x, decimales=3):
    return f"{x:.{decimales}f}".replace(".", ",")


def main():
    h = json.load(open(HISTORIAL, encoding="utf-8"))
    tr = [(x["step"], x["loss"]) for x in h if "loss" in x]
    # el historial repite la última validación (paso 322): una por paso
    ev = sorted({x["step"]: x["eval_loss"] for x in h if "eval_loss" in x}.items())
    media = media_movil_geometrica(tr, VENTANA)

    plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5,
                         "ytick.labelsize": 7.5, "font.family": "Linux Libertine G"})
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, ALTO_PULGADAS), dpi=300)

    ax.plot(*zip(*media), lw=1.3, color=AZUL, solid_capstyle="round")
    ax.plot(*zip(*ev), lw=1.3, color=NARANJO, marker="o", ms=3.4, mec="white", mew=0.7)

    # nombre y valor final de cada línea, al extremo derecho, en tinta de texto
    for (x, y), nombre in ((ev[-1], "validación"), (media[-1], "entrenamiento")):
        ax.annotate(nombre + "\n" + coma(y), (x, y), xytext=(5, 0), textcoords="offset points",
                    va="center", ha="left", color=TINTA, fontsize=7.5, linespacing=1.05,
                    annotation_clip=False)

    # épocas: una línea fina y el nombre de cada una arriba
    ax.axvline(PASOS_POR_EPOCA, color="#b5b5b5", lw=0.6, zorder=0)
    for x, texto in ((PASOS_POR_EPOCA / 2, "época 1"), (PASOS_POR_EPOCA * 1.5, "época 2")):
        ax.text(x, 1.0, texto, ha="center", va="top", color=TENUE, fontsize=7.5)

    ax.set_yscale("log")
    marcas = [0.001, 0.01, 0.1, 1]
    ax.yaxis.set_major_locator(FixedLocator(marcas))
    ax.yaxis.set_major_formatter(FixedFormatter([f"{m:g}".replace(".", ",") for m in marcas]))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylim(0.0007, 1.15)
    ax.set_xlim(0, 2 * PASOS_POR_EPOCA)
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.set_xlabel("paso de entrenamiento", color=TINTA)
    # título del eje vertical en horizontal, sobre el eje: se lee sin girar la cabeza
    fig.text(0.015, 0.985, "pérdida (nats por token, escala log)", ha="left", va="top", color=TINTA)

    ax.grid(axis="y", color=GRILLA, lw=0.5)
    ax.set_axisbelow(True)
    ax.tick_params(colors=TENUE, labelcolor=TINTA, width=0.5, length=2.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_linewidth(0.5)
    ax.spines[["left", "bottom"]].set_color(TENUE)

    # márgenes fijos: a la izquierda el título del eje, a la derecha los nombres de las líneas
    fig.subplots_adjust(left=0.12, right=0.73, bottom=0.24, top=0.86)
    fig.savefig(SALIDA)
    print(f"{len(tr)} pasos de entrenamiento, {len(ev)} validaciones -> {SALIDA.relative_to(RAIZ)}")
    print("validación:", ", ".join(f"{p}: {v:.4f}" for p, v in ev))
    print(f"entrenamiento suavizado al final: {media[-1][1]:.4f}")


if __name__ == "__main__":
    main()
