# IF2116 ML Project B04: Pola Penggunaan Perangkat Rumah Pintar

Repository final project mata kuliah **IF2116 Pembelajaran Mesin** (Universitas Mikroskil).

| | |
|---|---|
| **Project ID** | B04 |
| **Judul** | Pola Penggunaan Perangkat Rumah Pintar (clustering, unsupervised learning) |
| **Kelas / Kelompok** | IF-B PAGI / Kelompok 10 |
| **Dosen** | Al Hamidy |
| **Anggota** | Ipaldi Sembiring (231112081), Mikkael Raynala Tampubolon (231112313), Muhammad Dhani Irvansyah (231112747) |
| **Dataset** | *Smart Home Dataset with Weather Information* (Kaggle, taranvee), `HomeC.csv` |

## Ringkasan
Jam-jam penggunaan listrik sebuah rumah pintar (8.399 jam, 22 fitur) dikelompokkan dengan clustering. Setelah baseline, model tambahan, feature engineering, representasi berbasis perilaku, diagnosis, dan Grid Search (120 konfigurasi), **model akhir adalah K-Means, k=2, StandardScaler, representasi B** (12 perangkat dan 3 fitur waktu).

| Data | Silhouette | Davies-Bouldin | Cluster 0 | Cluster 1 |
|---|---|---|---|---|
| Latih (6.719 jam) | 0,264 | 2,592 | 82,5% | 17,5% |
| Uji (1.680 jam) | 0,252 | 2,667 | 82,9% | 17,1% |

- **Cluster 0** (82,6% jam): jam tenang. **Cluster 1** (17,4% jam): jam aktivitas dapur dan ruang tamu (Kitchen 14 dan Living room sekitar 21 kali lebih besar), terutama pagi (06 sampai 08) dan sore sampai malam; total daya sekitar 1,7 kali cluster 0.
- 12,6% jam bermasalah (Silhouette negatif), seluruhnya di cluster 1: jam peralihan di antara kedua cluster.
- Hasil stabil pada pembagian kronologis (ARI 0,958), nilai acak, dan derau kecil sampai sedang; Silhouette sekitar 0,25 berarti struktur cluster lemah.

## Struktur repository
```
README.md, requirements.txt, .gitignore
docs/               gambaran proyek, rumusan masalah, deskripsi dataset, referensi (docs/milestone/: dokumen per milestone)
data/               panduan memperoleh dataset (dataset tidak disimpan di repository)
notebooks/          notebook per milestone (pemetaan ke tahap ada di notebooks/README.md)
src/                modul Python: praproses, fitur, model, evaluasi, visualisasi, run_final_model.py
experiments/        hasil eksperimen: baseline, kandidat model, fitur, tuning, perbandingan
results/            hasil model akhir: figures, tables, evaluation, error_analysis
models/             model akhir (parameter JSON) dan model_config.json
reports/            laporan M1 sampai M7 dan final_report
reproducibility/    environment, random state, konfigurasi eksperimen, instruksi menjalankan
```

## Cara menjalankan
**Colab:** buka notebook di `notebooks/`, pilih Runtime, Run all (dataset diunduh otomatis lewat `kagglehub`).

**Lokal:**
```bash
pip install -r requirements.txt
python src/run_final_model.py
```
Hasil yang diharapkan dan opsi lain ada di `reproducibility/run_instructions.md`.

## Milestone
| Milestone | Isi | Laporan |
|---|---|---|
| 1 (UTS) | Baseline K-Means, GMM, Agglomerative, PCA | `reports/M1/` |
| 2 | DBSCAN dan uji kestabilan | `reports/M2/` |
| 3 | Feature engineering dan feature selection | `reports/M3/` |
| 4 | Representasi berbasis perilaku (A vs B) | `reports/M4/` |
| 5 | Diagnosis kegagalan model | `reports/M5/` |
| 6 | Hyperparameter tuning dan pemilihan model | `reports/M6/` |
| 7 | Interpretasi, kesalahan, ketahanan, reproducibility | `reports/M7/` |

## Keterbatasan
- Interval 1 baris = 1 menit dan zona waktu UTC-5 adalah asumsi dari pola data, bukan keterangan resmi dataset.
- Pembagian data dan validasi silang acak per jam (jam bersebelahan mirip); pembagian kronologis diuji pada Milestone 7.
- Tidak ada label benar, sehingga evaluasi memakai metrik internal dan penafsiran manual.
- Hanya satu rumah dan satu tahun (1 Januari sampai 15 Desember 2016); agregasi per jam menyembunyikan kejadian singkat.
- Silhouette sekitar 0,25: hasil dibaca sebagai pembagian praktis jam sepi dan jam aktif, bukan kelompok alami yang tegas.
