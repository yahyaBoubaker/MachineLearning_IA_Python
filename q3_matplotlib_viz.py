"""
Rattrapage - Initiation Python IA
Question 3 - Visualisation des donnees avec Matplotlib (4 points)

Auteur : Yahya
"""

import pandas as pd
import matplotlib.pyplot as plt

# Chargement des donnees
df = pd.read_csv("clients.csv")

# ---------------------------------------------------------------------------
# 1. Histogramme de la distribution des ages des clients
# ---------------------------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["age"], bins=10, color="steelblue", edgecolor="black")
plt.title("Distribution des ages des clients")
plt.xlabel("Age")
plt.ylabel("Nombre de clients")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("q3_histogramme_ages.png")
plt.show()

# ---------------------------------------------------------------------------
# 2. Nuage de points : age (abscisse) / montant d'achat (ordonnee)
# ---------------------------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df["age"], df["montant_achat"], color="darkorange", alpha=0.7)
plt.title("Montant d'achat en fonction de l'age")
plt.xlabel("Age")
plt.ylabel("Montant d'achat (euros)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("q3_nuage_points_age_montant.png")
plt.show()

# ---------------------------------------------------------------------------
# 3. Graphique en barres : montant moyen des achats par ville
# ---------------------------------------------------------------------------
montant_moyen_ville = df.groupby("ville")["montant_achat"].mean().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(montant_moyen_ville.index, montant_moyen_ville.values, color="seagreen")
plt.title("Montant moyen des achats par ville")
plt.xlabel("Ville")
plt.ylabel("Montant moyen des achats (euros)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("q3_barres_montant_par_ville.png")
plt.show()

print("Graphiques generes et enregistres :")
print(" - q3_histogramme_ages.png")
print(" - q3_nuage_points_age_montant.png")
print(" - q3_barres_montant_par_ville.png")
