# Cara Menjalankan Ulang

## Opsi 1: Google Colab (notebook)
1. Buka notebook di folder `notebooks/` (mis. `...Milestone7.ipynb`) di Google Colab.
2. Pilih Runtime, Run all. Dataset diunduh otomatis lewat `kagglehub`.
3. Hasil disimpan ke folder `hasil_milestone7` dan diunduh sebagai zip pada sel terakhir.

## Opsi 2: Lokal (skrip Python)
```bash
git clone https://github.com/IPALDI-1/IF2116-ML-Project-B04.git
cd IF2116-ML-Project-B04
pip install -r requirements.txt
python src/run_final_model.py                 # unduh dataset otomatis dari Kaggle
python src/run_final_model.py data/raw/HomeC.csv   # atau pakai berkas yang sudah diunduh
```

## Hasil yang diharapkan
```
Data per jam: (8399, 22) | latih: (6719, 22) | uji: (1680, 22)
 Data  Jumlah jam  Silhouette  Davies-Bouldin  Calinski-Harabasz  Cluster 0 (%)  Cluster 1 (%)
Latih        6719       0.264           2.592            642.276         82.527         17.473
  Uji        1680       0.252           2.667            145.457         82.857         17.143
Jam bermasalah (seluruh data): 12.6%
```
Versi paket lain dapat menghasilkan angka yang sedikit berbeda pada ribuan desimal.
