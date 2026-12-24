"""Metrik evaluasi clustering."""
import numpy as np
import pandas as pd
from sklearn.metrics import (silhouette_score, silhouette_samples, davies_bouldin_score,
                             calinski_harabasz_score, adjusted_rand_score)


def ringkas(Z, label, nama):
    return {"Data": nama, "Jumlah jam": len(label),
            "Silhouette": silhouette_score(Z, label),
            "Davies-Bouldin": davies_bouldin_score(Z, label),
            "Calinski-Harabasz": calinski_harabasz_score(Z, label),
            "Cluster 0 (%)": (label == 0).mean() * 100,
            "Cluster 1 (%)": (label == 1).mean() * 100}


def jam_bermasalah(Z, label):
    """Silhouette per jam dan penanda jam bermasalah (Silhouette < 0)."""
    s = silhouette_samples(Z, label)
    return pd.DataFrame({"cluster": label, "silhouette": s, "bermasalah": s < 0})


def kestabilan(label_a, label_b):
    return adjusted_rand_score(label_a, label_b)
