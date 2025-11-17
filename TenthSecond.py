import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.ticker as ticker

# --- Налаштування ---
csv_file = '5a8bf301-5df0-4ddb-afb3-2bf23e4e17fe_Data.csv'
indicator_name = 'Population, total'
print(f"Завантажую дані з файлу: {csv_file}...")

try:
    # --- 1. Завантаження та базова підготовка ---
    df = pd.read_csv(csv_file)
    # Отримуємо список колонок-років (напр. "2004 [YR2004]")
    year_columns = [col for col in df.columns if col.startswith('20') and '[YR' in col]
    # Отримуємо список років як чисел (напр. 2004)
    years = [int(col.split(' ')[0]) for col in year_columns]

    print("\n--- Виконується Завдання 2.1: Побудова лінійного графіка... ---")
    
    country_1 = 'Ukraine'
    country_2 = 'Czechia'
    
    # Фільтруємо дані для 2.1
    df_filtered_2_1 = df[
        (df['Country Name'].isin([country_1, country_2])) &
        (df['Series Name'] == indicator_name)
    ]

    if df_filtered_2_1.empty or len(df_filtered_2_1['Country Name'].unique()) < 2:
        print(f"Помилка 2.1: Не вдалося знайти дані для обох країн ({country_1}, {country_2}) за показником '{indicator_name}'.")
    else:
        data_to_plot = {}
        for country in [country_1, country_2]:
            country_data = df_filtered_2_1[df_filtered_2_1['Country Name'] == country]
            values = country_data[year_columns].values.flatten()
            data_to_plot[country] = pd.to_numeric(values, errors='coerce')
            
        # Побудова графіка
        plt.figure(figsize=(12, 7))
        plt.plot(years, data_to_plot[country_1], label=country_1, color='blue', marker='o')
        plt.plot(years, data_to_plot[country_2], label=country_2, color='orange', marker='s')
        
        # Налаштування графіка
        plt.title(f"Динаміка показника: '{indicator_name}'", fontsize=16)
        plt.xlabel('Рік', fontsize=12)
        plt.ylabel('Значення показника', fontsize=12)
        ax = plt.gca()
        ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: format(int(x), ',')))
        ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        
        # Збереження графіка
        task_2_1_filename = 'task_2_1_line_plot_ukr_cze.png'
        plt.savefig(task_2_1_filename)
        print(f"Завдання 2.1 виконано. Графік збережено як '{task_2_1_filename}'")
        plt.clf() # Очищуємо графік, щоб він не наклався на наступний

    print("\n--- Завдання 2.2: Стовпчасті діаграми (режим меню) ---")
    
    while True: 
        
        # --- Отримання даних від користувача ---
        country_input = input("\nВведіть назву країни (напр, 'Poland', 'Germany') або 'вихід' для завершення: ").strip()

        # --- Перевірка на вихід ---
        if country_input.lower() == 'вихід' or country_input.lower() == 'exit':
            print("Завершення програми. До побачення!")
            break # Виходимо з циклу while

        # --- Фільтрація даних (якщо це не команда виходу) ---
        country_data_2_2 = df[
            (df['Country Name'].str.lower() == country_input.lower()) &
            (df['Series Name'] == indicator_name)
        ]

        if country_data_2_2.empty:
            # Якщо країну не знайдено, повідомляємо про це і повертаємось на початок циклу
            print(f"Помилка: Країну '{country_input}' не знайдено у даних.")
            print("Спробуйте іншу назву (наприклад, 'United States', 'Czechia').")
        else:
            # --- Якщо країну знайдено, будуємо графік ---
            values = country_data_2_2[year_columns].values.flatten()
            values_numeric = pd.to_numeric(values, errors='coerce')
            
            plt.figure(figsize=(12, 7))
            plt.bar(years, values_numeric, color='skyblue')
            
            country_name_proper = country_data_2_2['Country Name'].values[0]
            plt.title(f"'{indicator_name}' для країни: {country_name_proper}", fontsize=16)
            plt.xlabel('Рік', fontsize=12)
            plt.ylabel('Значення показника', fontsize=12)
            
            ax = plt.gca()
            ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: format(int(x), ',')))
            plt.xticks(years[::2], rotation=45) 
            plt.tight_layout()
            
            # Робимо ім'я файлу безпечним (напр. "united_states")
            safe_filename = country_input.lower().replace(" ", "_").replace(",", "").replace("'", "")
            task_2_2_filename = f'task_2_2_bar_chart_{safe_filename}.png'
            
            plt.savefig(task_2_2_filename)
            print(f"Діаграму для '{country_name_proper}' збережено як '{task_2_2_filename}'")
            plt.clf() # Очищуємо, щоб бути готовими до наступної ітерації

except FileNotFoundError:
    print(f"Помилка: Файл '{csv_file}' не знайдено. Переконайтесь, що він у тій самій папці.")
except Exception as e:
    print(f"Сталася неочікувана помилка: {e}")