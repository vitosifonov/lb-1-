# Лабораторная работа 10 — Поиск аномалий методом Изолирующего леса
# Сивка Виталий, ОКБИ-305

import numpy as np
from sklearn.ensemble import IsolationForest

print("=== Лабораторная 10: Изолирующий лес ===")

np.random.seed(42)
normal = np.random.normal(0, 1, (200, 2))
anomalies = np.random.uniform(-6, 6, (20, 2))
X = np.vstack([normal, anomalies])

model = IsolationForest(contamination=0.1, random_state=42)
preds = model.fit_predict(X)

n_anomalies = (preds == -1).sum()
print("Всего точек:", len(X))
print("Обнаружено аномалий:", n_anomalies)
print("Доля аномалий:", round(n_anomalies / len(X), 2))

print("\nПример нормальной точки:", X[0].round(2), "→", "норма" if preds[0] == 1 else "аномалия")
print("Пример аномальной точки:", X[-1].round(2), "→", "аномалия" if preds[-1] == -1 else "норма")
