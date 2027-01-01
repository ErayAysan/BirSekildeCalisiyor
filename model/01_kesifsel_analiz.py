"""Keşifsel veri analizi: fiyatın dağılımı ve özelliklerle ilişkisi."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from on_isleme import VERI

CIKTI = Path(__file__).resolve().parent / "sonuclar" / "eda"
CIKTI.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(VERI / "ml_ozellik_tablosu.csv")
fiyat = "hedef_fiyat_usd"

print(df[fiyat].describe())
print("Eksik değerler:\n", df.isna().sum())

df[fiyat].plot.hist(bins=50, title="Gecelik fiyat dağılımı")
plt.xlabel("USD")
plt.savefig(CIKTI / "fiyat_dagilimi.png", dpi=120)
plt.close()

df.boxplot(column=fiyat, by="oda_tipi")
plt.suptitle("")
plt.title("Oda tipine göre fiyat")
plt.savefig(CIKTI / "oda_tipi_fiyat.png", dpi=120)
plt.close()

df.groupby("kapasite")[fiyat].median().plot(marker="o", title="Kapasiteye göre medyan fiyat")
plt.savefig(CIKTI / "kapasite_fiyat.png", dpi=120)
plt.close()

df.plot.scatter(x="bolge_medyan_geliri_usd", y=fiyat, alpha=0.3, title="Bölge geliri ve fiyat")
plt.savefig(CIKTI / "gelir_fiyat.png", dpi=120)
plt.close()

sayisal = df[["kapasite", "yatak_odasi_sayisi", "bolge_medyan_geliri_usd", fiyat]]
print("Fiyatla korelasyon:\n", sayisal.corr()[fiyat].sort_values(ascending=False))