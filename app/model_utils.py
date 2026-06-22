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
    "freight_value",
    "product_category_name_english",
    "delivery_delay",
    "order_purchase_timestamp"
]


class ColumnSelector(BaseEstimator, TransformerMixin):
    
    def __init__(self, idx):
        self.idx = idx

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return X[:, self.idx]



def get_business_requirements():
    """Returns a text description of the input file requirements.."""
    reqs = f"""
    ### File requirements:
    1. Format: **.csv** or **.xlsx**.
    2. The file must contain the following columns:
    {', '.join([f'`{f}`' for f in FEATURES])}
    3. Data type: Numeric values.
    """
    return reqs


def predict(df):
    """
    Takes a DataFrame and returns an array with binary predictions (0 or 1).
    """
    model = joblib.load('model_pipeline.pkl')
    threshold = joblib.load('threshold.pkl')
    marketing_cols = ['business_segment', 'lead_type', 'lead_behaviour_profile', 'business_type', 'origin', 'won_date']
    df['has_marketing_features'] = df[marketing_cols].notna().any(axis=1).astype(int)
    df['purchase_date_month'] = pd.to_datetime(df['order_purchase_timestamp']).dt.month
    df['order_value'] = df['price'] + df['freight_value']
    df['delay_vs_expected'] = df['delivery_delay'] / (df['total_delivery_days'] + 1)
    df['freight_rat'] = df['freight_value'] / (df['price'] + 1)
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

    #y_pred = model.predict(df)
    y_proba = model.predict_proba(df)[:, 1]
    y_pred = (y_proba >= threshold).astype(int)

    
    return y_pred