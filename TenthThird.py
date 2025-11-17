import matplotlib.pyplot as plt
import json

print("Виконується Завдання 3: Побудова кругової діаграми")

# --- Налаштування даних ---
json_file = 'precipitation_results.json' # Файл з даними

try:
    # Зчитування даних з JSON
    with open(json_file, 'r', encoding='utf-8') as f:
        precip_data = json.load(f)
        
    # Отримання значень
    total_rain = precip_data.get('total_rain_mm', 0)
    total_snow = precip_data.get('total_snow_mm', 0)
    
    # Перевірка, чи є дані для побудови
    if total_rain + total_snow > 0:
        
        # --- Підготовка даних для діаграми ---
        labels = ['Дощ (Rain)', 'Сніг (Snow)'] # Підписи секторів
        sizes = [total_rain, total_snow]       # Розміри секторів
        colors = ['#66b3ff', '#c2c2f0']      # Кольори секторів
        explode = (0.05, 0) # "Висунути" перший сектор (дощ)
        
        # --- Побудова діаграми ---
        plt.figure(figsize=(8, 8))
        plt.pie(sizes,
                explode=explode,
                labels=labels,
                colors=colors,
                autopct='%1.1f%%', # Відображення відсотків (1 знак після коми)
                shadow=True,       # Додати тінь
                startangle=90)     # Початковий кут
        
        # Додавання назви
        plt.title('Розподіл загальних опадів (Дощ vs Сніг)', fontsize=16)
        # Робимо діаграму круглою
        plt.axis('equal') 
        
        # Збереження графіка у файл
        task_3_filename = 'task_3_pie_chart.png'
        plt.savefig(task_3_filename)

        print(f"Діаграму для Завдання 3 збережено як '{task_3_filename}'")
        # plt.show() # Розкоментуйте цей рядок, якщо хочете побачити діаграму
    
    else:
        print("У файлі JSON немає даних для побудови діаграми.")
    plt.show()

except FileNotFoundError:
    print(f"Помилка: JSON-файл '{json_file}' не знайдено.")
except Exception as e:
    print(f"Під час виконання Завдання 3 сталася помилка: {e}")