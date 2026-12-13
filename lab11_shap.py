# Лабораторная работа 11 — Объяснимый ИИ (SHAP)
# Сивка Виталий, ОКБИ-305

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import shap

print("=== Лабораторная 11: SHAP ===")

np.random.seed(42)
X = pd.DataFrame({
    'Признак1': np.random.randn(150),
    'Признак2': np.random.randn(150),
    'Признак3': np.random.randn(150)
})
y = (X['Признак1'] + 0.5*X['Признак2'] > 0).astype(int)

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X, y)

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X)

print("Модель обучена. SHAP-значения рассчитаны.")
print("Средняя важность признаков (по модулю SHAP):")
importance = np.abs(shap_values[1]).mean(axis=0) if isinstance(shap_values, list) else np.abs(shap_values).mean(axis=0)
importance = np.array(importance).flatten()
for name, imp in zip(X.columns, importance):
    print(f"  {name}: {float(imp):.3f}")
