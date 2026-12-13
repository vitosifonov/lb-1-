# Лабораторная работа 6-7 — Шумы и обработка изображений
# Сивка Виталий, ОКБИ-305

import numpy as np
from PIL import Image, ImageFilter

print("=== Лабораторная 6-7: Шумы ===")

# Создаём чистое изображение
img = Image.new('RGB', (200, 200), color=(100, 150, 200))
arr = np.array(img)

# Добавляем гауссов шум
noise = np.random.normal(0, 25, arr.shape)
noisy = np.clip(arr + noise, 0, 255).astype(np.uint8)
img_noisy = Image.fromarray(noisy)
img_noisy.save("noisy.png")
print("Создано изображение с шумом: noisy.png")

# Фильтрация (размытие)
img_denoised = img_noisy.filter(ImageFilter.GaussianBlur(radius=2))
img_denoised.save("denoised.png")
print("Применено размытие для подавления шума: denoised.png")

print("Обработка шума завершена успешно.")
