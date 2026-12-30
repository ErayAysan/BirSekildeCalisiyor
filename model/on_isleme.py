"""Model eğitimi ve Streamlit uygulaması için ortak ön işleme.
Eğitimde ve canlı uygulamada verinin aynı şekilde hazırlanmasını sağlar."""

from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJE = Path(__file__).resolve().parent.parent
VERI = PROJE / "dashboard" / "data"

KATEGORIK = ["mahalle_grubu", "oda_tipi", "mulk_tipi", "iptal_politikasi"]
SAYISAL = ["kapasite", "yatak_odasi_sayisi", "bolge_medyan_geliri_usd", "super_ev_sahibi"]
OZELLIKLER = KATEGORIK + SAYISAL
HEDEF = "hedef_fiyat_usd"


def ozellik_tablosu_oku():
    """Hakan'ın özellik tablosunu okur; X (özellikler) ve y (fiyat) döndürür."""
    df = pd.read_csv(VERI / "ml_ozellik_tablosu.csv")
    df["super_ev_sahibi"] = df["super_ev_sahibi"].astype(str).str.lower().eq("true").astype(int)
    df["bolge_medyan_geliri_usd"] = df["bolge_medyan_geliri_usd"].fillna(df["bolge_medyan_geliri_usd"].median())
    return df[OZELLIKLER], df[HEDEF]


def pipeline_olustur(model, olcekle=False):
    """Ön işleme + model adımlarını tek bir pipeline'da birleştirir."""
    sayisal_islem = StandardScaler() if olcekle else "passthrough"
    on_isleme = ColumnTransformer([
        ("kategorik", OneHotEncoder(handle_unknown="ignore"), KATEGORIK),
        ("sayisal", sayisal_islem, SAYISAL),
    ])
    return Pipeline([("on_isleme", on_isleme), ("model", model)])


def girdiyi_hazirla(girdi):
    """Uygulamadaki form girdisini modelin beklediği tek satırlık tabloya çevirir."""
    mahalle = pd.read_csv(VERI / "mart_mahalle_ozet.csv")
    gelir = mahalle.loc[mahalle["mahalle_grubu"] == girdi["mahalle_grubu"], "bolge_medyan_geliri_usd"].dropna()
    satir = dict(girdi)
    satir["bolge_medyan_geliri_usd"] = float(gelir.iloc[0]) if len(gelir) else float(mahalle["bolge_medyan_geliri_usd"].median())
    satir["super_ev_sahibi"] = int(bool(girdi["super_ev_sahibi"]))
    return pd.DataFrame([satir])[OZELLIKLER]