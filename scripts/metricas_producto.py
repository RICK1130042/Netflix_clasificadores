"""Mide la cobertura a capacidad fija en la prueba histórica del notebook."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    data = pd.read_csv(ROOT / "netflix_customer_churn.csv")
    bundle = joblib.load(ROOT / "modelo_churn_netflix.joblib")
    _, test = train_test_split(data, test_size=.2, random_state=42, stratify=data["churned"])
    features = pd.get_dummies(test, columns=["subscription_type"], dtype=int)
    scores = bundle["modelo"].predict_proba(features.reindex(columns=bundle["columnas"], fill_value=0))[:, 1]
    ranked = test.assign(score=scores).sort_values(["score", "customer_id"], ascending=[False, True])
    selected = ranked.head(len(test) // 5)
    positives = int(test["churned"].sum())
    hits = int(selected["churned"].sum())
    print(f"Prueba: {len(test)}; cupo: {len(selected)}; abandonos: {positives}; capturados: {hits}")
    print(f"Cobertura={hits / positives:.2%}; precisión={hits / len(selected):.2%}; techo={len(selected) / positives:.2%}")
