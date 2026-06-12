import pandas as pd
import numpy as np
import pickle

# import sys 
# try:
#     from numpy.core import numeric as _core_numeric
#     sys.modules['numpy._core.numeric'] = _core_numeric
# except ImportError:
#     pass

try:
    df_full = pd.read_pickle("../data/features/olist_features_df.pkl")

    df_sample = df_full.sample(n=200, random_state=42) 

    df_sample.to_csv("test_sample.csv", index=False, encoding='utf-8')
    
    df_sample.to_excel("test_sample.xlsx", index=False)

    print("Файлы 'test_sample.csv' и 'test_sample.xlsx' успешно созданы (20 строк).")

except FileNotFoundError:
    print("Ошибка: Не удалось найти файл по пути '../data/features/olist_features_df.pkl'")
except KeyError as e:
    print(f"Ошибка: В исходном файле отсутствуют некоторые колонки: {e}")