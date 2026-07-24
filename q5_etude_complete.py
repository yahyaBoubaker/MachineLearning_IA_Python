"""
Rattrapage - Initiation Python IA
Question 5 - Etude complete d'un jeu de donnees (4 points)

Auteur : Yahya
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# ---------------------------------------------------------------------------
# 1. Chargement des donnees avec Pandas
# ---------------------------------------------------------------------------
df = pd.read_csv("ventes.csv")

print("=" * 60)
print("ETUDE COMPLETE DU JEU DE DONNEES ventes.csv")
print("=" * 60)

# ---------------------------------------------------------------------------
# 2. Analyse exploratoire : dimensions, valeurs manquantes, statistiques
# ---------------------------------------------------------------------------
print(f"\nDimensions du jeu de donnees : {df.shape[0]} lignes, {df.shape[1]} colonnes")

print("\n--- Valeurs manquantes par colonne ---")
print(df.isnull().sum())

print("\n--- Statistiques descriptives ---")
print(df.describe())

# ---------------------------------------------------------------------------
# 3. Matrice de correlation entre les variables numeriques
# ---------------------------------------------------------------------------
variables_numeriques = df[["temperature", "budget_publicitaire", "ventes"]]
matrice_correlation = variables_numeriques.corr()

print("\n--- Matrice de correlation ---")
print(matrice_correlation.round(3))

# ---------------------------------------------------------------------------
# 4. Affichage graphique de la matrice de correlation
# ---------------------------------------------------------------------------
plt.figure(figsize=(6, 5))
plt.imshow(matrice_correlation, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Coefficient de correlation")
plt.xticks(range(len(matrice_correlation.columns)), matrice_correlation.columns, rotation=45)
plt.yticks(range(len(matrice_correlation.columns)), matrice_correlation.columns)

for i in range(len(matrice_correlation.columns)):
    for j in range(len(matrice_correlation.columns)):
        plt.text(j, i, f"{matrice_correlation.iloc[i, j]:.2f}",
                  ha="center", va="center", color="black")

plt.title("Matrice de correlation")
plt.tight_layout()
plt.savefig("q5_matrice_correlation.png")
plt.show()

# ---------------------------------------------------------------------------
# 5. Regression lineaire multivariee : ventes ~ temperature + budget_publicitaire
# ---------------------------------------------------------------------------
X = df[["temperature", "budget_publicitaire"]]
y = df["ventes"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# ---------------------------------------------------------------------------
# 6. Evaluation du modele (R2)
# ---------------------------------------------------------------------------
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)

print(f"\n--- Evaluation du modele ---")
print(f"Coefficient de determination (R2) : {r2:.4f}")

# ---------------------------------------------------------------------------
# 7. Coefficients associes aux variables explicatives
# ---------------------------------------------------------------------------
print("\n--- Coefficients du modele ---")
for variable, coef in zip(X.columns, model.coef_):
    print(f"  {variable:22s} : {coef:.4f}")
print(f"  {'intercept (ordonnee)':22s} : {model.intercept_:.4f}")

# ---------------------------------------------------------------------------
# 8. Resume des resultats et interpretation
# ---------------------------------------------------------------------------
print("\n" + "=" * 60)
print("RESUME ET INTERPRETATION")
print("=" * 60)
print(f"""
Le modele de regression lineaire explique environ {r2*100:.1f} % de la
variance des ventes (R2 = {r2:.4f}) a partir de la temperature et du
budget publicitaire.

Le coefficient associe a la temperature ({model.coef_[0]:.3f}) indique
qu'une hausse d'un degre est associee, toutes choses egales par ailleurs,
a une variation des ventes de {model.coef_[0]:.2f} unites.

Le coefficient associe au budget publicitaire ({model.coef_[1]:.4f})
indique qu'une augmentation d'un euro du budget publicitaire est associee
a une variation des ventes de {model.coef_[1]:.4f} unites, ce qui, ramene
a un budget de 100 euros, represente environ {model.coef_[1]*100:.2f} unites
de ventes supplementaires.

La matrice de correlation confirme que ces deux variables sont positivement
liees aux ventes, le budget publicitaire ayant l'influence la plus forte.
""")
print("=" * 60)
