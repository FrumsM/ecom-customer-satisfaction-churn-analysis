import pandas as pd
import numpy as np

# 1. Список факторов (названия колонок), которые ожидает модель
# Сюда позже добавите реальные названия признаков
FEATURES = [
    "town",
    "orders_count",
    "interaction_count",
    "client_tenure_months",
    "support_category_score"
]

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

def predict(df):
    """
    Заглушка для модели. 
    Принимает DataFrame, возвращает массив с прогнозами.
    """
    # Имитация работы модели (заменяем на model.predict(df[FEATURES]))
    # Генерируем случайный CSAT от 1 до 5
    size = len(df)
    predictions = np.random.uniform(1.0, 5.0, size).round(2)
    return predictions

def predict_single(input_data):
    """
    Заглушка для одиночного прогноза.
    input_data: dict {feature_name: value}
    """
    # Имитация работы (заменяем на model.predict(pd.DataFrame([input_data])))
    prediction = np.random.uniform(1.0, 5.0)
    return round(prediction, 2)