# Model Akhir

Model akhir: **K-Means, k=2, `n_init=100`, `random_state=42`**, dengan StandardScaler, pada representasi B (12 perangkat dan 3 fitur waktu).

- `model_config.json`: konfigurasi dan hasil utama model akhir.
- `final_model/parameter_model_akhir.json`: parameter model yang sudah dilatih (rata-rata dan skala scaler, pusat cluster terstandar, urutan label). Disimpan sebagai JSON, bukan berkas pickle, supaya tidak bergantung pada versi scikit-learn.

Memprediksi dari parameter tanpa melatih ulang:
```python
import json, sys; sys.path.insert(0, "src")
from models import prediksi_dari_dict
parameter = json.load(open("models/final_model/parameter_model_akhir.json"))
label = prediksi_dari_dict(parameter, X_baru)   # X_baru: DataFrame dengan kolom representasi B
```
Label 0 = cluster besar (jam tenang), label 1 = cluster kecil (jam aktivitas dapur dan ruang tamu).
