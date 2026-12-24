# Deskripsi Dataset

*Smart Home Dataset with Weather Information* (Kaggle, pengunggah taranvee), berkas `HomeC.csv`:
https://www.kaggle.com/datasets/taranvee/smart-home-dataset-with-weather-information

- Mentah: 503.911 baris dan 32 kolom, data per menit dari satu rumah (daya tiap perangkat dalam kW dan data cuaca).
- Setelah praproses: 8.399 jam dan 22 fitur (1 Januari sampai 15 Desember 2016).
- Praproses: buang baris terakhir yang tidak valid; rekonstruksi waktu (1 baris = 1 menit, awal digeser 5 jam; ini asumsi dari pola data, bukan keterangan resmi dataset); `cloudCover` ke numerik; buang kolom kembar (`House overall`, `Solar`); rata-rata per jam untuk 13 kolom perangkat dan 6 kolom cuaca; tambah `hour_sin`, `hour_cos`, `weekend`.
- Pembagian data: acak 80/20 (`random_state=42`): 6.719 jam latih, 1.680 jam uji.
- Dataset tidak disimpan di repository (sekitar 125 MB); lihat `data/README.md`.

Rincian tambahan: `docs/milestone/DATASET.md`.
