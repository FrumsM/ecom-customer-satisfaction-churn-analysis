import streamlit as st
import pandas as pd
import model_utils as mu
from io import BytesIO

st.set_page_config(page_title="CSAT Predictor", layout="wide")

# Инициализируем хранилище в session_state, если его еще нет
if 'df_result' not in st.session_state:
    st.session_state.df_result = None

st.title("📊 Прогноз индекса удовлетворенности (CSAT)")

tab1, tab2 = st.tabs(["Массовый прогноз (File)", "Одиночный прогноз (Single)"])

# --- ВКЛАДКА 1: МАССОВЫЙ ПРОГНОЗ ---
with tab1:
    st.header("Загрузка данных для прогноза")
    
    with st.expander("ℹ️ Требования к входному файлу"):
        st.markdown(mu.get_business_requirements())

    uploaded_file = st.file_uploader("Выберите файл (.csv или .xlsx)", type=["csv", "xlsx"])

    # Если пользователь загрузил новый файл, очищаем старые результаты
    if uploaded_file:
        # Мы используем имя файла как ключ, чтобы понять, что файл сменился
        if "last_uploaded_file" not in st.session_state or st.session_state.last_uploaded_file != uploaded_file.name:
            st.session_state.df_result = None
            st.session_state.last_uploaded_file = uploaded_file.name

    if uploaded_file is not None:
        try:
            # Читаем файл только если прогноз еще не сделан (для экономии ресурсов)
            if uploaded_file.name.endswith('.csv'):
                df_input = pd.read_csv(uploaded_file)
            else:
                df_input = pd.read_excel(uploaded_file)

            col1, col2 = st.columns(2)
            col1.metric("Количество строк", df_input.shape[0])
            col2.metric("Количество столбцов", df_input.shape[1])
            st.write("Предпросмотр данных (первые 5 строк):")
            st.dataframe(df_input.head())

            # Кнопка запуска прогноза
            if st.button("Запустить прогноз", type="primary"):
                missing_cols = [c for c in mu.FEATURES if c not in df_input.columns]
                
                if missing_cols:
                    st.error(f"В файле отсутствуют колонки: {', '.join(missing_cols)}")
                else:
                    with st.spinner('Расчет прогнозов...'):
                        # Делаем копию и добавляем прогноз
                        res_df = df_input.copy()
                        res_df['predicted_CSAT'] = mu.predict(res_df)
                        
                        # СОХРАНЯЕМ В СОСТОЯНИЕ
                        st.session_state.df_result = res_df
            
            # ЕСЛИ РЕЗУЛЬТАТ ЕСТЬ В ПАМЯТИ - ПОКАЗЫВАЕМ ЕГО
            if st.session_state.df_result is not None:
                st.divider()
                st.subheader("Результаты прогноза")
                st.dataframe(st.session_state.df_result.head(10))

                # Подготовка файла для скачивания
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

# --- ВКЛАДКА 2: ОДИНОЧНЫЙ ПРОГНОЗ ---
with tab2:
    st.header("Ручной ввод данных клиента")
    
    input_values = {}
    cols = st.columns(2)
    for i, feature in enumerate(mu.FEATURES):
        with cols[i % 2]:
            input_values[feature] = st.number_input(f"Параметр: {feature}", value=0.0, key=f"single_{feature}")

    if st.button("Рассчитать CSAT"):
        result = mu.predict_single(input_values)
        st.divider()
        st.metric(label="Прогнозный CSAT", value=result)
        
        if result >= 4:
            st.success("Высокая лояльность")
        elif result >= 3:
            st.warning("Средняя лояльность")
        else:
            st.error("Риск оттока")