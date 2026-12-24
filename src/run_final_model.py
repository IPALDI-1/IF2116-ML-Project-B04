"""Menjalankan ulang model akhir dan mencetak hasil utama (sama dengan Milestone 7, Bagian 6).

Pemakaian:  python src/run_final_model.py [path_HomeC.csv]
Tanpa argumen, dataset diunduh otomatis dari Kaggle (kagglehub).
"""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from data_preprocessing import unduh_dataset, siapkan_data
from feature_selection import representasi_B
from models import ModelAkhir
from evaluation import ringkas, jam_bermasalah


def main(csv=None):
    df_raw = pd.read_csv(csv, low_memory=False) if csv else unduh_dataset()
    hourly, X_train, X_test = siapkan_data(df_raw)
    print("Data per jam:", hourly.shape, "| latih:", X_train.shape, "| uji:", X_test.shape)
    XB_latih, XB_uji = representasi_B(X_train), representasi_B(X_test)
    model = ModelAkhir().fit(XB_latih)
    Z_latih, Z_uji = model.transform(XB_latih), model.transform(XB_uji)
    lab_latih, lab_uji = model.predict(XB_latih), model.predict(XB_uji)
    hasil = pd.DataFrame([ringkas(Z_latih, lab_latih, "Latih"), ringkas(Z_uji, lab_uji, "Uji")])
    print(hasil.round(3).to_string(index=False))
    XB_semua = representasi_B(hourly)
    err = jam_bermasalah(model.transform(XB_semua), model.predict(XB_semua))
    print("Jam bermasalah (seluruh data): %.1f%%" % (err["bermasalah"].mean() * 100))
    return model, hasil


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
