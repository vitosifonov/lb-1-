# Лабораторная работа 4 — Генерация простых изображений
# Сивка Виталий, ОКБИ-305

import numpy as np
from PIL import Image

print("=== Лабораторная 4: Генерация изображений ===")

# 1. Случайный шум
noise = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
img_noise = Image.fromarray(noise)
img_noise.save("noise.png")
print("Создано изображение шума: noise.png")

# 2. Градиент
gradient = np.zeros((100, 200, 3), dtype=np.uint8)
for x in range(200):
    gradient[:, x, 0] = int(255 * x / 200)
img_grad = Image.fromarray(gradient)
img_grad.save("gradient.png")
print("Создано изображение градиента: gradient.png")

# 3. Шахматная доска
checker = np.zeros((100, 100, 3), dtype=np.uint8)
for i in range(10):
    for j in range(10):
        if (i + j) % 2 == 0:
            checker[i*10:(i+1)*10, j*10:(j+1)*10] = [255, 255, 255]
img_check = Image.fromarray(checker)
img_check.save("checker.png")
print("Создано изображение шахматной доски: checker.png")

print("\nВсе изображения успешно сгенерированы.")
