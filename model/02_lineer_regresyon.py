"""1. algoritma: Doğrusal Regresyon ile gecelik fiyat tahmini (temel model)."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from on_isleme import ozellik_tablosu_oku, pipeline_olustur


SONUC = Path(__file__).resolve().parent / "sonuclar"
SONUC.mkdir(exist_ok=True)


X, y = ozellik_tablosu_oku()
X_egitim, X_test, y_egitim, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = pipeline_olustur(LinearRegression(), olcekle=True)
model.fit(X_egitim, y_egitim)
tahmin = model.predict(X_test)

cv_mae = -cross_val_score(pipeline_olustur(LinearRegression(), olcekle=True),
                          X, y, cv=5, scoring="neg_mean_absolute_error")

metrikler = {
    "model": "Doğrusal Regresyon",
    "MAE": round(mean_absolute_error(y_test, tahmin), 2),
    "RMSE": round(float(np.sqrt(mean_squared_error(y_test, tahmin))), 2),
    "R2": round(r2_score(y_test, tahmin), 3),
    "CV_MAE_ortalama": round(float(cv_mae.mean()), 2),
}
(SONUC / "lineer_metrikler.json").write_text(
    json.dumps(metrikler, ensure_ascii=False, indent=2), encoding="utf-8")
print(metrikler)


plt.figure(figsize=(6, 6))
plt.scatter(y_test, tahmin, alpha=0.4)
sinir = [0, max(y_test.max(), tahmin.max())]
plt.plot(sinir, sinir, "r--")
plt.xlabel("Gerçek fiyat (USD)")
plt.ylabel("Tahmin (USD)")
plt.title("Doğrusal Regresyon: Tahmin ve Gerçek")
plt.tight_layout()
plt.savefig(SONUC / "lineer_tahmin_gercek.png", dpi=120)