# Лабораторная работа 5 — Вероятностные и обобщённо-регрессионные сети
# Сивка Виталий, ОКБИ-305

import numpy as np
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

print("=== Лабораторная 5 ===")

np.random.seed(42)
X = np.random.rand(300, 3)
y = 2*X[:,0] + 3*X[:,1]**2 - X[:,2] + np.random.normal(0, 0.1, 300)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = MLPRegressor(hidden_layer_sizes=(50, 30), max_iter=500, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("MSE:", round(mean_squared_error(y_test, y_pred), 4))
print("R2:", round(r2_score(y_test, y_pred), 3))
print("Пример предсказания:", round(y_pred[0], 3), "| Реальное:", round(y_test[0], 3))
