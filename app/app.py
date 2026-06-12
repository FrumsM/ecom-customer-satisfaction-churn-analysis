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

if 'df_result' not in st.session_state:
    st.session_state.df_result = None

tab1 = st.tabs(["Массовый прогноз (File)"])


with tab1[0]:
    st.header("Загрузка данных для прогноза")

    uploaded_file = st.file_uploader("Выберите файл (.csv или .xlsx)", type=["csv", "xlsx"])

    if uploaded_file:

        if "last_uploaded_file" not in st.session_state or st.session_state.last_uploaded_file != uploaded_file.name:
            st.session_state.df_result = None
            st.session_state.last_uploaded_file = uploaded_file.name  

    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

            st.success("Файл успешно загружен!")
            col1, col2 = st.columns(2)
            col1.metric("Количество строк", df.shape[0])
            col2.metric("Количество столбцов", df.shape[1])

            st.write("Предпросмотр данных (первые 5 строк):")
            st.dataframe(df.head())

            if st.button("Запустить прогноз"):
                missing_cols = [c for c in mu.FEATURES if c not in df.columns]
                
                if missing_cols:
                    st.error(f"В файле отсутствуют необходимые колонки: {', '.join(missing_cols)}")
                else:
                    with st.spinner('Расчет прогнозов...'):
                        res_df = df.copy()
                        predictions = mu.predict(res_df)
                        res_df['predicted_CSAT'] = predictions
                        res_df['predicted_CSAT'] = np.where(res_df['predicted_CSAT'] == 1, 'satisfied', 'not_satisfied')
                        st.session_state.df_result = res_df

            if st.session_state.df_result is not None:
                st.divider()
                st.subheader("Результаты прогноза")
                st.dataframe(st.session_state.df_result.head(10))
                output = BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    st.session_state.df_result.to_excel(writer, index=False, sheet_name='Predictions')
                
                st.download_button(
                    label="📥 Скачать результат (.xlsx)",
                    data=output.getvalue(),
                    file_name="csat_predictions.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )            
        except Exception as e:
            st.error(f"Ошибка при обработке файла: {e}")
