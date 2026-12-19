"""
Carte LinkedIn « Père Noël secret » : ce script CALCULE ses propres résultats
(simulation) puis les affiche sur une carte aux couleurs de Noël.
Dépendances : numpy, matplotlib   |   Exécution : python visuel_pere_noel_carte.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

rng = np.random.default_rng()           # pas de graine fixe : ce sont VOS résultats
TAILLES, ESSAIS = (3, 5, 10, 50), 100_000

resultats = {}
for n in TAILLES:
    base = np.arange(n)
    resultats[n] = np.mean([np.any(rng.permutation(n) == base) for _ in range(ESSAIS)])
    print(f"{n:>3} participants : {resultats[n]:.1%} de tirages ratés")

# --- Carte 1200 x 627 -----------------------------------------------------------
FOND, BLANC, GRIS, BLEU = "#142D4E", "#F8FAFC", "#A9B8CC", "#168BC4"
VERT, OR, ROUGE = "#2E6F5E", "#D9B35C", "#B4402F"

fig = plt.figure(figsize=(12, 6.27), dpi=100, facecolor=FOND)
ax = fig.add_axes([0, 0, 1, 1], facecolor=FOND)
ax.set_xlim(0, 12); ax.set_ylim(0, 6.27); ax.axis("off")

# neige discrète
neige = np.random.default_rng(7)
ax.scatter(neige.uniform(0, 12, 70), neige.uniform(0, 6.27, 70),
           s=neige.uniform(3, 14, 70), color=BLANC, alpha=0.35, edgecolor="none")

# textes
ax.text(0.6, 5.35, "Père Noël secret", family="serif", style="italic", fontsize=34, color=BLANC, va="center")
ax.text(0.6, 4.7, "Si chacun tire un nom au hasard, combien de tirages",
        fontsize=13, color=GRIS, va="center")
ax.text(0.6, 4.35, "tombent sur quelqu'un qui se tire lui-même ?", fontsize=13, color=GRIS, va="center")

y = 3.4
for n in TAILLES:
    ax.text(0.6, y, f"{n} participants", fontsize=14, color=GRIS, va="center")
    ax.text(4.2, y, f"{resultats[n]:.1%}".replace(".", ","), family="serif", style="italic",
            fontsize=26, color=BLANC, va="center", ha="left")
    ax.plot([0.6, 6.4], [y - 0.38, y - 0.38], color="#2B4A73", lw=1)
    y -= 0.78

ax.text(0.6, 0.3, f"Simulation Python · {ESSAIS:,} tirages par taille de groupe".replace(",", " "),
        fontsize=10, color=GRIS, va="center")

# sapin plat, sobre
cx = 9.4
for base_y, haut, larg in ((1.1, 1.6, 1.9), (2.1, 1.5, 1.5), (3.0, 1.4, 1.1)):
    ax.add_patch(Polygon([[cx - larg, base_y], [cx + larg, base_y], [cx, base_y + haut]], color=VERT))
ax.add_patch(plt.Rectangle((cx - 0.18, 0.7), 0.36, 0.45, color="#6B4A2F"))
ax.scatter([cx], [4.55], marker="*", s=420, color=OR, zorder=5)
for (px, py, c) in ((cx - 0.9, 1.45, ROUGE), (cx + 0.7, 1.75, OR), (cx - 0.3, 2.35, OR),
                    (cx + 0.55, 2.75, ROUGE), (cx - 0.35, 3.3, ROUGE), (cx + 0.2, 3.75, OR)):
    ax.scatter([px], [py], s=70, color=c, zorder=5)

fig.savefig("visuel_pere_noel_carte.png", facecolor=FOND)