# Rumusan Masalah

## Masalah
Pola penggunaan perangkat listrik pada sebuah rumah pintar berbeda menurut waktu dan kondisi cuaca, tetapi pola itu belum terlihat jelas dari data konsumsi mentah per menit.

## Tujuan
Mengelompokkan jam-jam penggunaan listrik ke dalam cluster dengan karakteristik konsumsi perangkat yang serupa, lalu menafsirkan cluster itu sebagai pola penggunaan perangkat.

## Pertanyaan proyek
1. Apakah jam-jam penggunaan listrik membentuk kelompok yang dapat dibedakan?
2. Algoritma, representasi fitur, dan hyperparameter apa yang menghasilkan pembagian paling layak dan stabil?
3. Bagaimana tafsir tiap cluster, dan seberapa andal pembagian itu?

## Batasan
- Tidak ada label benar, sehingga evaluasi memakai metrik internal (Silhouette, Davies-Bouldin, Calinski-Harabasz), kestabilan (Adjusted Rand Index), dan penafsiran profil cluster.
- Dataset dan rumusan masalah tidak berubah dari Milestone 1 sampai 7.
