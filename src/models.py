"""Model akhir: StandardScaler + K-Means (k=2, n_init=100, random_state=42) pada representasi B."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

PARAMETER_FINAL = {"n_clusters": 2, "n_init": 100, "random_state": 42}


class ModelAkhir:
    """Scaler dan K-Means dilatih hanya pada data latih. Label diurutkan: 0 = cluster besar, 1 = cluster kecil."""

    def fit(self, X_latih):
        self.kolom = list(X_latih.columns)
        self.scaler = StandardScaler().fit(X_latih)
        self.km = KMeans(**PARAMETER_FINAL).fit(self.scaler.transform(X_latih))
        urut = np.argsort(-np.bincount(self.km.labels_))
        self.peta = {int(lama): baru for baru, lama in enumerate(urut)}
        self.urut = urut
        return self

    def transform(self, X):
        return self.scaler.transform(X[self.kolom])

    def predict(self, X):
        return np.array([self.peta[l] for l in self.km.predict(self.transform(X))])

    def pusat_cluster_asli(self):
        """Pusat cluster dalam satuan asli (urut cluster 0 lalu 1)."""
        return self.scaler.inverse_transform(self.km.cluster_centers_)[self.urut]

    def ke_dict(self):
        """Ekspor parameter model (scaler, pusat cluster, urutan label) agar dapat disimpan sebagai JSON."""
        return {"kolom": self.kolom,
                "scaler_mean": self.scaler.mean_.tolist(), "scaler_scale": self.scaler.scale_.tolist(),
                "pusat_cluster_terstandar": self.km.cluster_centers_.tolist(),
                "peta_label": {str(k): v for k, v in self.peta.items()},
                "parameter": PARAMETER_FINAL}


def prediksi_dari_dict(parameter, X):
    """Memprediksi label cluster dari parameter JSON (tanpa melatih ulang): standarisasi, pusat terdekat, urutan label."""
    Z = (X[parameter["kolom"]].values - np.array(parameter["scaler_mean"])) / np.array(parameter["scaler_scale"])
    pusat = np.array(parameter["pusat_cluster_terstandar"])
    lama = ((Z[:, None, :] - pusat[None, :, :]) ** 2).sum(axis=2).argmin(axis=1)
    return np.array([parameter["peta_label"][str(l)] for l in lama])
