# Notebook

Notebook disusun **per milestone** (bukan per tahap), dan tiap notebook memuat seluruh kode, keluaran, dan penjelasannya. Pemetaan ke tahap yang disarankan:

| Tahap | Notebook |
|---|---|
| 01 Data understanding, 02 EDA | `Milestone1` (bagian A sampai W), `Milestone3` (analisis fitur) |
| 03 Preprocessing | `Milestone1`, `Milestone3` (praproses dan feature engineering) |
| 04 Baseline model | `Milestone1` (K-Means baseline) |
| 05 Candidate models | `Milestone1` (GMM, Agglomerative), `Milestone2` (DBSCAN) |
| 06 Advanced experiments | `Milestone3`, `Milestone4`, `Milestone5` (feature selection, representasi B, diagnosis) |
| 07 Hyperparameter tuning | `Milestone6` (Grid Search 120 konfigurasi) |
| 08 Model comparison | `Milestone6` (bagian 8 dan 9) |
| 09 Final model evaluation | `Milestone7` (evaluasi, interpretasi, kesalahan, ketahanan, reproducibility) |

Kode inti yang dipakai berulang tersedia juga sebagai modul Python di `src/`. Semua notebook dijalankan di Google Colab dan mengunduh dataset otomatis.
