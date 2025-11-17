import matplotlib.pyplot as plt
import numpy as np

print("Виконується Завдання 1: Побудова графіка функції")

# --- Налаштування графіка ---

# Визначення діапазону x.
x = np.linspace(0.01, 4, 500)
# Розрахунок y
y = (np.sin(10 * x) * np.sin(3 * x)) / (x**2)

# Створення малюнка
plt.figure(figsize=(10, 6))

# Побудова графіка з вказаними параметрами:
# color='blue' - синій колір
# linestyle='-' - суцільна лінія
# linewidth=2 - товщина лінії 2
# label='...' - текст для легенди
plt.plot(x, y, color='blue', linestyle='-', linewidth=2, label='Y(x) = sin(10x)*sin(3x)/x^2')

# --- Оформлення графіка ---

# Додавання назви
plt.title('Графік функції Y(x) = sin(10x)*sin(3x)/x^2', fontsize=16)
# Підпис осі X
plt.xlabel('Вісь x', fontsize=12)
# Підпис осі Y
plt.ylabel('Вісь Y(x)', fontsize=12)
# Виведення легенди
plt.legend(fontsize=10)
# Додавання сітки
plt.grid(True)

# Збереження графіка у файл
task_1_filename = 'task_1_function_plot.png'
plt.savefig(task_1_filename)

print(f"Графік для Завдання 1 збережено як '{task_1_filename}'")
plt.show()