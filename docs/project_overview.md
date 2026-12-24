# Gambaran Proyek

| | |
|---|---|
| Project ID | B04 |
| Judul | Pola Penggunaan Perangkat Rumah Pintar |
| Mata kuliah | IF2116 Pembelajaran Mesin, kelas IF-B PAGI, dosen Al Hamidy |
| Kelompok | 10 |
| Anggota | Ipaldi Sembiring (231112081), Mikkael Raynala Tampubolon (231112313), Muhammad Dhani Irvansyah (231112747) |
| Jenis masalah | Unsupervised learning (clustering) |
| Dataset | Smart Home Dataset with Weather Information (Kaggle, taranvee) |
| Model akhir | K-Means, k=2, StandardScaler, representasi B (12 perangkat dan 3 fitur waktu) |

## Alur milestone
| Milestone | Isi | Notebook |
|---|---|---|
| 1 (UTS) | Baseline K-Means, kandidat GMM dan Agglomerative, uji PCA | `Milestone1` |
| 2 | Model tambahan DBSCAN dan uji kestabilan | `Milestone2` |
| 3 | Analisis fitur, feature engineering, feature selection | `Milestone3` |
| 4 | Representasi berbasis perilaku (tanpa cuaca), eksperimen A vs B | `Milestone4` |
| 5 | Diagnosis kegagalan model dan uji kekokohan | `Milestone5` |
| 6 | Hyperparameter tuning (Grid Search, 120 konfigurasi), pemilihan model akhir | `Milestone6` |
| 7 | Interpretasi, analisis kesalahan, uji ketahanan, reproducibility | `Milestone7` |

## Hasil utama
Model akhir menghasilkan Silhouette 0,264 (latih) dan 0,252 (uji): struktur cluster lemah, dibaca sebagai pembagian praktis jam tenang (82,6% jam) dan jam aktivitas dapur dan ruang tamu (17,4% jam). Rincian ada di `reports/M7/Laporan_Milestone7_B04.pdf`.
