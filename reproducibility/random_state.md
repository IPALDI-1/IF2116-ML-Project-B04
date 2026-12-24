# Random state

| Bagian | Nilai |
|---|---|
| Pembagian latih/uji (80/20) | `random_state=42` |
| K-Means (semua milestone) | `random_state=42`; model akhir `n_init=100` |
| Validasi silang (Milestone 6) | `KFold(5, shuffle=True, random_state=42)` |
| PCA | `random_state=42` |
| Bootstrap dan derau (Milestone 7, Bagian 9) | `random_state=0` |

Dengan `n_init=100`, hasil model akhir tidak bergantung pada nilai `random_state` (10 nilai diuji: inersia identik, ARI terendah 0,999). Pelatihan ulang dengan seed yang sama menghasilkan label identik.
