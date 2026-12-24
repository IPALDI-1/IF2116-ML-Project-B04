"""Praproses data: dari HomeC.csv (per menit) menjadi data per jam (8.399 jam x 22 fitur)."""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

KOLOM_CUACA = ["temperature", "humidity", "windSpeed", "cloudCover", "pressure", "visibility"]
KOLOM_WAKTU = ["hour_sin", "hour_cos", "weekend"]
RANDOM_STATE = 42


def unduh_dataset():
    """Mengunduh dataset dari Kaggle lewat kagglehub dan mengembalikan DataFrame mentah."""
    import kagglehub
    path = kagglehub.dataset_download("taranvee/smart-home-dataset-with-weather-information")
    return pd.read_csv(path + "/HomeC.csv", low_memory=False)


def bersihkan(df_raw):
    """Membuang baris tidak valid, merekonstruksi waktu (1 baris = 1 menit, geser -5 jam), dan membuang kolom kembar."""
    df = df_raw.dropna(subset=["use [kW]"]).copy()
    start = pd.to_datetime(int(df["time"].iloc[0]), unit="s") - pd.Timedelta(hours=5)
    df["time"] = pd.date_range(start, periods=len(df), freq="min")
    df["cloudCover"] = pd.to_numeric(df["cloudCover"], errors="coerce")
    return df.drop(columns=["House overall [kW]", "Solar [kW]"])


def agregasi_per_jam(df):
    """Rata-rata per jam untuk kolom perangkat dan cuaca, ditambah fitur waktu."""
    perangkat = [c for c in df.columns if "[kW]" in c
                 and c not in ["use [kW]", "gen [kW]", "Kitchen 38 [kW]"]]
    hourly = df.set_index("time")[perangkat + KOLOM_CUACA].resample("h").mean()
    hourly["hour_sin"] = np.sin(2 * np.pi * hourly.index.hour / 24)
    hourly["hour_cos"] = np.cos(2 * np.pi * hourly.index.hour / 24)
    hourly["weekend"] = (hourly.index.dayofweek >= 5).astype(int)
    return hourly


def bagi_data(hourly, test_size=0.2, random_state=RANDOM_STATE):
    """Pembagian acak latih/uji (80/20)."""
    return train_test_split(hourly, test_size=test_size, random_state=random_state)


def siapkan_data(df_raw):
    """Jalur lengkap: mentah -> per jam -> (hourly, X_train, X_test)."""
    hourly = agregasi_per_jam(bersihkan(df_raw))
    X_train, X_test = bagi_data(hourly)
    return hourly, X_train, X_test
