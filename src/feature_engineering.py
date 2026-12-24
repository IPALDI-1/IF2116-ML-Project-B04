"""Fitur turunan yang dipakai pada eksperimen Milestone 3 (rekayasa fitur)."""
import numpy as np


def kolom_daya(df):
    return [c for c in df.columns if c.endswith("[kW]")]


def rekayasa_fitur(df):
    """Menambah total pemanas dan total dapur, lalu transformasi log1p pada daya dalam watt (eksperimen M3).
    Kolom daya diganti namanya dari [kW] menjadi log[W]."""
    out = df.copy()
    out["Heating total [kW]"] = df["Furnace 1 [kW]"] + df["Furnace 2 [kW]"]
    out["Kitchen total [kW]"] = df["Kitchen 12 [kW]"] + df["Kitchen 14 [kW]"]
    kolom_log = kolom_daya(df) + ["Heating total [kW]", "Kitchen total [kW]"]
    for c in kolom_log:
        out[c] = np.log1p(out[c] * 1000)
    return out.rename(columns={c: c.replace("[kW]", "log[W]") for c in kolom_log})
