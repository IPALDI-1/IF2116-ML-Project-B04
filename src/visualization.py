"""Grafik ringkas untuk model akhir."""
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA


def plot_pca_dan_silhouette(Z_latih, Z_uji, label_uji, s_uji):
    pca = PCA(2, random_state=42).fit(Z_latih)
    P = pca.transform(Z_uji)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
    for k, warna in [(0, "tab:blue"), (1, "tab:red")]:
        ax[0].scatter(P[label_uji == k, 0], P[label_uji == k, 1], s=6, c=warna, label=f"Cluster {k}")
    ax[0].set_title("(a) Data uji pada proyeksi PCA"); ax[0].legend()
    ax[1].hist([s_uji[label_uji == 0], s_uji[label_uji == 1]], bins=40, stacked=True,
               color=["tab:blue", "tab:red"], label=["Cluster 0", "Cluster 1"])
    ax[1].axvline(0, color="black"); ax[1].set_title("(b) Sebaran Silhouette per jam (data uji)"); ax[1].legend()
    plt.tight_layout()
    return fig
