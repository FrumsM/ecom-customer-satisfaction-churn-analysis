import streamlit as st
import pandas as pd
import model_utils as mu
from io import BytesIO

import numpy as np
import pickle
from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PowerTransformer
from category_encoders import TargetEncoder
from sklearn.pipeline import Pipeline
from catboost import CatBoostClassifier

class ColumnSelector(BaseEstimator, TransformerMixin):
    
    def __init__(self, idx):
        self.idx = idx

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return X[:, self.idx]


st.set_page_config(page_title="CSAT Predictor", layout="wide")

st.title("📊 Прогноз индекса удовлетворенности (CSAT)")

# Создаем вкладки
tab1, tab2 = st.tabs(["Массовый прогноз (File)", "Одиночный прогноз (Single)"])

# --- ВКЛАДКА 1: МАССОВЫЙ ПРОГНОЗ ---
with tab1:
    st.header("Загрузка данных для прогноза")
    
    # Блок с описанием для бизнеса
    with st.expander("ℹ️ Требования к входному файлу", expanded=False):
        st.markdown(mu.get_business_requirements())

    uploaded_file = st.file_uploader("Выберите файл (.csv или .xlsx)", type=["csv", "xlsx"])

    if uploaded_file is not None:
        try:
            # Чтение файла
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

            # Вывод инфо о датасете
            st.success("Файл успешно загружен!")
            col1, col2 = st.columns(2)
            col1.metric("Количество строк", df.shape[0])
            col2.metric("Количество столбцов", df.shape[1])

            st.write("Предпросмотр данных (первые 5 строк):")
            st.dataframe(df.head())

            # Кнопка запуска
            if st.button("Запустить прогноз"):
                # Проверка наличия признаков
                # missing_cols = [c for c in mu.FEATURES if c not in df.columns]
                
                # if missing_cols:
                #     st.error(f"В файле отсутствуют необходимые колонки: {', '.join(missing_cols)}")
                # else:
                with st.spinner('Расчет прогнозов...'):
                    # Вызов функции-заглушки
                    predictions = mu.predict(df)
                    df['predicted_CSAT'] = predictions
                    
                    st.divider()
                    st.subheader("Результаты прогноза")
                    st.dataframe(df.head())

                    # Подготовка файла для скачивания
                    output = BytesIO()
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        df.to_excel(writer, index=False, sheet_name='Predictions')
                    
                    st.download_button(
                        label="📥 Скачать результат (.xlsx)",
                        data=output.getvalue(),
                        file_name="csat_predictions.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
        except Exception as e:
            st.error(f"Ошибка при обработке файла: {e}")

# --- ВКЛАДКА 2: ОДИНОЧНЫЙ ПРОГНОЗ ---
# with tab2:
#     st.header("Ручной ввод данных клиента")
    
#     st.write("Введите параметры ниже, чтобы получить прогноз для конкретного случая:")
    
#     # Динамическая генерация полей ввода на основе FEATURES
#     input_values = {}
    
#     # Разделим поля на 2 колонки для красоты
#     cols = st.columns(2)
#     for i, feature in enumerate(mu.FEATURES):
#         with cols[i % 2]:
#             input_values[feature] = st.number_input(f"Параметр: {feature}", value=0.0)

#     if st.button("Рассчитать CSAT"):
#         with st.spinner('Считаем...'):
#             result = mu.predict_single(input_values)
            
#             # Красивый вывод результата
#             st.divider()
#             st.balloons()
#             st.markdown(f"### Прогнозный CSAT: `{result}`")
            
#             # Визуальный индикатор
#             if result >= 4:
#                 st.success("Высокая лояльность")
#             elif result >= 3:
#                 st.warning("Средняя лояльность")
#             else:
#                 st.error("Риск оттока / Неудовлетворенность")