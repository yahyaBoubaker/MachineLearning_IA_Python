# Rattrapage - Initiation Python IA

**Formation :** Bachelor B3 Dev
**Auteur :** Yahya

## Contenu du dépôt

| Fichier | Description |
|---|---|
| `q1_numpy_analysis.py` | Question 1 — Analyse numérique des ventes journalières avec NumPy (moyenne, médiane, écart-type, normalisation z-score) |
| `q2_pandas_clients.py` | Question 2 — Manipulation de `clients.csv` avec Pandas (stats descriptives, montant moyen par ville, extraction des clients premium) |
| `q3_matplotlib_viz.py` | Question 3 — Visualisation des données avec Matplotlib (histogramme, nuage de points, graphique en barres) |
| `q4_sklearn_regression.py` | Question 4 — Régression linéaire (montant d'achat ~ âge) avec Scikit-Learn |
| `q5_etude_complete.py` | Question 5 — Étude complète de `ventes.csv` : exploration, matrice de corrélation, régression linéaire multivariée |
| `clients.csv` | Jeu de données clients (id_client, age, ville, montant_achat) |
| `clients_premium.csv` | Extraction générée par `q2_pandas_clients.py` (clients > 500 €) |
| `ventes.csv` | Jeu de données ventes (date, temperature, budget_publicitaire, ventes) |

## Exécution

```bash
pip install numpy pandas matplotlib scikit-learn

python q1_numpy_analysis.py
python q2_pandas_clients.py
python q3_matplotlib_viz.py
python q4_sklearn_regression.py
python q5_etude_complete.py
```

Chaque script est autonome, commenté et produit une sortie console lisible (et des graphiques `.png` pour les questions 3 à 5).
