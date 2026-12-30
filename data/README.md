# Data

Dataset 

1. notebook dan `src/run_final_model.py` mengunduhnya lewat `kagglehub`:
   `kagglehub.dataset_download("taranvee/smart-home-dataset-with-weather-information")`
2.  unduh `HomeC.csv` dari https://www.kaggle.com/datasets/taranvee/smart-home-dataset-with-weather-information, simpan di `data/raw/`, lalu jalankan `python src/run_final_model.py data/raw/HomeC.csv`.

| Folder | Isi |
|---|---|
| `raw/` | Berkas mentah `HomeC.csv` (tidak di-commit) |
| `processed/` | Data per jam hasil praproses bila disimpan (tidak di-commit) |
| `external/` | Tidak dipakai (tidak ada data eksternal) |
