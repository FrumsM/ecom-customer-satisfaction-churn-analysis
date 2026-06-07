import pandas as pd
import numpy as np
import pickle

# 1. Список факторов (названия колонок), которые ожидает модель
# Сюда позже добавите реальные названия признаков
FEATURES = [
    "num__payment_value",
    "num__total_delivery_days",
    "num__price",
    "high_cat__product_category_name_english",
    "num__order_value",
    "num__delay_vs_expected",
    "num__purchase_date_month",
    "num__freight_rat",
]

#  "num__product_weight_g",
#     "num__product_name_lenght",
#     "num__payment_installments",
#     "num__seller_working_age_share",
#     "num__freight_value",
#     "num__delivery_eff",
#     "num__distance_km",
#     "num__delivery_delay",
#     "num__product_height_cm",
#     "high_cat__seller_state",
#     "num__customer_city_area",
#     "num__product_description_lenght"

def get_business_requirements():
    """Возвращает текстовое описание требований к входному файлу."""
    reqs = f"""
    ### Требования к файлу:
    1. Формат: **.csv** или **.xlsx**.
    2. Файл должен содержать следующие колонки:
    {', '.join([f'`{f}`' for f in FEATURES])}
    3. Тип данных: Числовые значения.
    """
    return reqs

# def predict(df):
#     """
#     Заглушка для модели. 
#     Принимает DataFrame, возвращает массив с прогнозами.
#     """
#     # Имитация работы модели (заменяем на model.predict(df[FEATURES]))
#     # Генерируем случайный CSAT от 1 до 5
#     size = len(df)
#     predictions = np.random.uniform(1.0, 5.0, size).round(2)
#     return predictions

# def predict_single(input_data):
#     """
#     Заглушка для одиночного прогноза.
#     input_data: dict {feature_name: value}
#     """
#     # Имитация работы (заменяем на model.predict(pd.DataFrame([input_data])))
#     prediction = np.random.uniform(1.0, 5.0)
#     return round(prediction, 2)


# Загружаем модели
with open('model_pipeline.pkl', 'rb') as f:
    model = pickle.load(f)  # Это best_tuned_pipeline

with open('threshold.pkl', 'rb') as f:
    threshold = pickle.load(f)  # Это best_threshold_f1

def predict(df):
    """
    Принимает DataFrame, возвращает массив с бинарными прогнозами (0 или 1).
    """
    # Получаем вероятности положительного класса (1)
    y_proba = model.predict_proba(df)[:, 1]
    
    # Применяем порог для получения бинарных меток
    y_pred = (y_proba >= threshold).astype(int)
    
    return y_pred

def predict_single(input_data):
    """
    Прогноз для одного наблюдения.
    input_data: dict {feature_name: value}
    """
    df_single = pd.DataFrame([input_data])
    
    # Получаем вероятность
    proba = model.predict_proba(df_single)[0, 1]
    
    # Применяем порог
    prediction = 1 if proba >= threshold else 0
    
    return prediction