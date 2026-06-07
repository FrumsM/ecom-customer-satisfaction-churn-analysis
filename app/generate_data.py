import pandas as pd
import numpy as np
import pickle

import sys 
try:
    from numpy.core import numeric as _core_numeric
    sys.modules['numpy._core.numeric'] = _core_numeric
except ImportError:
    pass

# 1. Список ваших признаков (колонки, которые нам нужны)
FEATURES = [
    "num__payment_value",
    "num__total_delivery_days",
    "num__price",
    "high_cat__product_category_name_english",
    "num__order_value",
    "num__delay_vs_expected",
    "num__purchase_date_month",
    "num__freight_rat",
    "num__product_weight_g",
    "num__product_name_lenght",
    "num__payment_installments",
    "num__seller_working_age_share",
    "num__freight_value",
    "num__delivery_eff",
    "num__distance_km",
    "num__delivery_delay",
    "num__product_height_cm",
    "high_cat__seller_state",
    "num__customer_city_area",
    "num__product_description_lenght"
]

# 2. Читаем исходный файл
try:
    df_full = pd.read_pickle("../data/features/olist_features_df.pkl")
    
    # 3. Выбираем только нужные колонки (из списка FEATURES)
    # Используем этот метод, чтобы не упасть с ошибкой, если какой-то колонки нет
    df_filtered = df_full[FEATURES]

    # 4. Берем 20 случайных строк
    # replace=False гарантирует, что строки будут разными (уникальными)
    df_sample = df_filtered.sample(n=20, random_state=42) 

    # 5. Сохраняем в CSV
    df_sample.to_csv("test_sample.csv", index=False, encoding='utf-8')
    
    # 6. Сохраняем в Excel
    df_sample.to_excel("test_sample.xlsx", index=False)

    print("Файлы 'test_sample.csv' и 'test_sample.xlsx' успешно созданы (20 строк).")

except FileNotFoundError:
    print("Ошибка: Не удалось найти файл по пути '../data/features/olist_features_df.pkl'")
except KeyError as e:
    print(f"Ошибка: В исходном файле отсутствуют некоторые колонки: {e}")