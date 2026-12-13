# Лабораторная работа 12 — Генетические алгоритмы (отбор признаков)
# Сивка Виталий, ОКБИ-305

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

print("=== Лабораторная 12: Генетический алгоритм ===")

np.random.seed(42)
X = np.random.randn(200, 8)
y = (X[:, 0] + X[:, 1] - X[:, 2] > 0).astype(int)

def fitness(individual):
    selected = [i for i, bit in enumerate(individual) if bit == 1]
    if len(selected) == 0:
        return 0
    scores = cross_val_score(RandomForestClassifier(n_estimators=30, random_state=42),
                             X[:, selected], y, cv=3)
    return scores.mean()

pop_size = 20
n_gen = 15
n_features = 8

population = [np.random.randint(0, 2, n_features) for _ in range(pop_size)]

for gen in range(n_gen):
    fitnesses = [fitness(ind) for ind in population]
    best_idx = np.argmax(fitnesses)
    if gen % 5 == 0:
        print(f"Поколение {gen}: лучший fitness = {fitnesses[best_idx]:.3f}, признаки = {population[best_idx]}")

    new_pop = [population[best_idx].copy()]
    while len(new_pop) < pop_size:
        p1, p2 = np.random.choice(pop_size, 2, replace=False)
        child = np.where(np.random.rand(n_features) < 0.5, population[p1], population[p2])
        if np.random.rand() < 0.2:
            mut_idx = np.random.randint(n_features)
            child[mut_idx] = 1 - child[mut_idx]
        new_pop.append(child)
    population = new_pop

final_fitness = [fitness(ind) for ind in population]
best = population[np.argmax(final_fitness)]
print("\nИтог:")
print("Лучший набор признаков:", best)
print("Fitness:", round(max(final_fitness), 3))
