import joblib
import pandas as pd
import numpy as np
import pickle
from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PowerTransformer
from category_encoders import TargetEncoder
from sklearn.pipeline import Pipeline
from catboost import CatBoostClassifier

FEATURES = [
    "payment_value",
    "total_delivery_days",
    "price",
    "product_category_name_english",
    "order_value",
    "delay_vs_expected",
    "purchase_date_month",
    "freight_rat",
]

# data = pd.read_pickle("../data/features/olist_features_df.pkl")

# # print(data.head())


class ColumnSelector(BaseEstimator, TransformerMixin):
    
    def __init__(self, idx):
        self.idx = idx

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return X[:, self.idx]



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


# import joblib
# model = joblib.load('model_pipeline.pkl')


def predict(df):
    """
    Принимает DataFrame, возвращает массив с бинарными прогнозами (0 или 1).
    """
    import joblib
    model = joblib.load('model_pipeline.pkl')
    df['purchase_date_month'] = pd.to_datetime(df['order_purchase_timestamp']).dt.month

    # marketing flag
    marketing_cols = ['business_segment', 'lead_type', 'lead_behaviour_profile', 'business_type', 'origin', 'won_date']
    df['has_marketing_features'] = df[marketing_cols].notna().any(axis=1).astype(int)


    df.drop(columns=[
    'review_score',
    'early_csat',
    'early_delivered',
    'early_purchase',
    'review_comment_title',
    'review_comment_message',
    'review_creation_date',
    'review_answer_timestamp',
    'order_status',
    'not_delivered',
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date',
    'shipping_limit_date',
    'first_contact_date',
    'won_date',
    'product_category_name',
    'geolocation_customer_lat',
    'geolocation_customer_lng',
    'geolocation_seller_lat',
    'geolocation_seller_lng',
    'customer_city',
    'customer_state',
    'seller_city'], inplace=True, errors='ignore')

    df['order_value'] = df['price'] + df['freight_value']
    df['is_late'] = (df['delivery_delay'] > 0).astype(int)
    df['delay_vs_expected'] = df['delivery_delay'] / (df['total_delivery_days'] + 1)
    df['freight_rat'] = df['freight_value'] / (df['price'] + 1)
    df['delivery_eff'] = df['distance_km'] / (df['total_delivery_days'] + 1)
    df['customer_gdp_per_capita'] = df['customer_city_GDP'] / (df['customer_city_population'] + 1)
    df['customer_services_share'] = df['customer_city_gva_services'] / (df['customer_city_GDP'] + 1)
    df['customer_public_share'] = df['customer_city_gva_public'] / (df['customer_city_GDP'] + 1)
    df['customer_working_age_share'] = df['customer_city_ibge_15-59'] / (df['customer_city_population'] + 1)

    df['seller_gdp_per_capita'] = df['seller_city_GDP'] / (df['seller_city_population'] + 1)
    df['seller_services_share'] = df['seller_city_gva_services'] / (df['seller_city_GDP'] + 1)
    df['seller_public_share'] = df['seller_city_gva_public'] / (df['seller_city_GDP'] + 1)
    df['seller_working_age_share'] = df['seller_city_ibge_15-59'] / (df['seller_city_population'] + 1)
    cols_to_drop = [
        'customer_city_GDP',
        'customer_city_gva_services',
        'customer_city_gva_public',
        'customer_city_population',
        'customer_city_ibge_15-59',
        'seller_city_GDP',
        'seller_city_gva_services',
        'seller_city_gva_public',
        'seller_city_population',
        'seller_city_ibge_15-59'
    ]

    df.drop(columns=cols_to_drop, inplace=True)

    # selected_features = [
    # 'num__payment_value',
    # 'num__total_delivery_days',
    # 'num__order_value',
    # 'high_cat__product_category_name_english',
    # 'num__price', 
    # 'num__delay_vs_expected',
    # 'num__purchase_date_month',
    # 'num__freight_rat']

    # threshold = 15

    # num_cols = df.select_dtypes(include=['int64', 'float64', 'int32']).columns.tolist()
    # cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    # binary_cols = [col for col in num_cols if df[col].nunique() == 2]
    # num_cols = [col for col in num_cols if col not in binary_cols]
    # low_card_cols = [col for col in cat_cols if df[col].nunique() <= threshold]
    # high_card_cols = [col for col in cat_cols if df[col].nunique() > threshold]

    # preprocessor_3 = ColumnTransformer([
    #     ('num', PowerTransformer(), num_cols),
    #     ('bin', 'passthrough', binary_cols),
    #     ('low_cat', OneHotEncoder(handle_unknown='ignore'), low_card_cols),
    #     ('high_cat', TargetEncoder(), high_card_cols)
    # ])
    # all_features = model.named_steps['preprocessor'].get_feature_names_out()

    # selected_idx = [i for i, f in enumerate(all_features) if f in selected_features]

    # pipe_reduced = Pipeline([
    #     ('preprocessor', preprocessor_3),
    #     ('selector', ColumnSelector(selected_idx)),
    #     ('model', model.named_steps['model'])
    # ])
    # Получаем вероятности положительного класса (1)
    y_pred = model.predict(df)
    # y_pred = pipe_reduced.predict_proba(df)[:, 1]
    
    return y_pred

# res = predict(data.head(50))
# res = predict(data.sample(n=20, random_state=42))
# print(res)

# def predict_single(input_data):
#     """
#     Прогноз для одного наблюдения.
#     input_data: dict {feature_name: value}
#     """
#     df_single = pd.DataFrame([input_data])
    
#     # Получаем вероятность
#     proba = model.predict_proba(df_single)[0, 1]
    
#     # Применяем порог
#     prediction = 1 if proba >= threshold else 0
    
#     return prediction