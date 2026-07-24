"""
Rattrapage - Initiation Python IA
Question 2 - Manipulation de donnees avec Pandas (4 points)

Auteur : Yahya
"""

import pandas as pd

# ---------------------------------------------------------------------------
# 1. Chargement du fichier CSV
# ---------------------------------------------------------------------------
df = pd.read_csv("clients.csv")

# ---------------------------------------------------------------------------
# 2. Affichage : nombre total de clients, 5 premieres lignes, stats descriptives
# ---------------------------------------------------------------------------
print("=" * 60)
print("MANIPULATION DE DONNEES CLIENTS (Pandas)")
print("=" * 60)

nb_clients = len(df)
print(f"\nNombre total de clients : {nb_clients}")

print("\n--- 5 premieres lignes ---")
print(df.head())

print("\n--- Statistiques descriptives (variables numeriques) ---")
print(df.describe())

# ---------------------------------------------------------------------------
# 3. Montant moyen des achats par ville
# ---------------------------------------------------------------------------
montant_moyen_ville = df.groupby("ville")["montant_achat"].mean().round(2)
print("\n--- Montant moyen des achats par ville ---")
print(montant_moyen_ville)

# ---------------------------------------------------------------------------
# 4. Clients dont le montant d'achat est superieur a 500 euros
# ---------------------------------------------------------------------------
clients_premium = df[df["montant_achat"] > 500]
print(f"\n--- Clients premium (montant_achat > 500 euros) : {len(clients_premium)} client(s) ---")
print(clients_premium)

# ---------------------------------------------------------------------------
# 5. Sauvegarde de l'extraction dans clients_premium.csv
# ---------------------------------------------------------------------------
clients_premium.to_csv("clients_premium.csv", index=False)
print("\nFichier 'clients_premium.csv' enregistre avec succes.")

print("\n" + "=" * 60)
