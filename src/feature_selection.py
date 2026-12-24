"""Pemilihan fitur: seleksi varian (M3), representasi A (Konfigurasi C), dan representasi B (M4)."""
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from sklearn.preprocessing import MinMaxScaler
from data_preprocessing import KOLOM_WAKTU


def fitur_varian_rendah(X_train, ambang=0.001):
    """Fitur dengan varians (setelah MinMax) di bawah ambang; pada data ini hanya Garage door."""
    X_mm = pd.DataFrame(MinMaxScaler().fit_transform(X_train), columns=X_train.columns, index=X_train.index)
    vt = VarianceThreshold(ambang).fit(X_mm)
    return list(X_train.columns[~vt.get_support()])


def representasi_A(df, X_train=None):
    """Representasi A (Konfigurasi C, Milestone 3): 21 fitur setelah membuang fitur varians rendah."""
    dibuang = fitur_varian_rendah(X_train if X_train is not None else df)
    return df[[c for c in df.columns if c not in dibuang]]


def kolom_representasi_B(df):
    """Representasi B (Milestone 4): 15 fitur = 12 perangkat (tanpa Garage door) + 3 fitur waktu; tanpa cuaca."""
    daya = [c for c in df.columns if c.endswith("[kW]") and c != "Garage door [kW]"]
    return daya + KOLOM_WAKTU


def representasi_B(df):
    return df[kolom_representasi_B(df)]
