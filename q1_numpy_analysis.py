"""
Rattrapage - Initiation Python IA
Question 1 - Analyse numerique avec NumPy (4 points)

Auteur : Yahya
"""

import numpy as np

# ---------------------------------------------------------------------------
# 1. Creation du tableau NumPy a partir de la liste des ventes journalieres
# ---------------------------------------------------------------------------
ventes = [12, 15, 14, 10, 18, 20, 17, 16, 13, 19, 22, 21, 18, 17, 23]
ventes_array = np.array(ventes)

# ---------------------------------------------------------------------------
# 2. Moyenne, mediane et ecart-type des ventes
# ---------------------------------------------------------------------------
moyenne = np.mean(ventes_array)
mediane = np.median(ventes_array)
ecart_type = np.std(ventes_array)

# ---------------------------------------------------------------------------
# 3. Ventes superieures a la moyenne
# ---------------------------------------------------------------------------
ventes_superieures = ventes_array[ventes_array > moyenne]

# ---------------------------------------------------------------------------
# 4. Normalisation des donnees (z-score) : (A - A_barre) / sigma_A
# ---------------------------------------------------------------------------
ventes_normalisees = (ventes_array - moyenne) / ecart_type

# ---------------------------------------------------------------------------
# 5. Affichage lisible des resultats
# ---------------------------------------------------------------------------
print("=" * 60)
print("ANALYSE NUMERIQUE DES VENTES JOURNALIERES (NumPy)")
print("=" * 60)

print(f"\nTableau des ventes (milliers d'euros) :\n{ventes_array}")

print("\n--- Statistiques descriptives ---")
print(f"Moyenne     : {moyenne:.2f}")
print(f"Mediane     : {mediane:.2f}")
print(f"Ecart-type  : {ecart_type:.2f}")

print(f"\n--- Ventes superieures a la moyenne ({moyenne:.2f}) ---")
print(ventes_superieures)

print("\n--- Ventes normalisees (z-score) ---")
np.set_printoptions(precision=2, suppress=True)
print(ventes_normalisees)

print("\n" + "=" * 60)
