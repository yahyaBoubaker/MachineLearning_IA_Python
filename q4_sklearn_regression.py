"""
Rattrapage - Initiation Python IA
Question 4 - Regression lineaire avec Scikit-Learn (4 points)

Auteur : Yahya
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# ---------------------------------------------------------------------------
# 1. Chargement des donnees depuis clients.csv
# ---------------------------------------------------------------------------
df = pd.read_csv("clients.csv")

# ---------------------------------------------------------------------------
# 2. Construction de X (age) et y (montant d'achat)
# ---------------------------------------------------------------------------
X = df[["age"]]
y = df["montant_achat"]

# ---------------------------------------------------------------------------
# 3. Division du jeu de donnees : 80% entrainement / 20% test
# ---------------------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------------------------------------------------------------------
# 4. Entrainement de la regression lineaire
# ---------------------------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# ---------------------------------------------------------------------------
# 5. Evaluation du modele : R2 et MSE
# ---------------------------------------------------------------------------
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print("=" * 60)
print("REGRESSION LINEAIRE - montant_achat en fonction de age")
print("=" * 60)
print(f"\nCoefficient (pente)   : {model.coef_[0]:.2f}")
print(f"Ordonnee a l'origine   : {model.intercept_:.2f}")
print(f"\nCoefficient de determination (R2) : {r2:.4f}")
print(f"Erreur quadratique moyenne (MSE)  : {mse:.2f}")

# ---------------------------------------------------------------------------
# 6. Graphique : donnees reelles + droite de regression
# ---------------------------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(X_test, y_test, color="darkorange", alpha=0.7, label="Donnees reelles (test)")

# Droite de regression sur l'ensemble de la plage d'age
X_range = pd.DataFrame({"age": sorted(df["age"].unique())})
y_range_pred = model.predict(X_range)
plt.plot(X_range["age"], y_range_pred, color="navy", linewidth=2, label="Droite de regression")

plt.title("Regression lineaire : montant d'achat vs age")
plt.xlabel("Age")
plt.ylabel("Montant d'achat (euros)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("q4_regression_lineaire.png")
plt.show()

print("\nGraphique enregistre : q4_regression_lineaire.png")
print("=" * 60)
