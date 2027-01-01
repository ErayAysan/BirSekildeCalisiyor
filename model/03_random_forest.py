"""2. algoritma: Random Forest, model karşılaştırması ve en iyi modelin kaydı."""
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split

from on_isleme import ozellik_tablosu_oku, pipeline_olustur

KLASOR = Path(__file__).resolve().parent
SONUC = KLASOR / "sonuclar"
SONUC.mkdir(exist_ok=True)

X, y = ozellik_tablosu_oku()
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = pipeline_olustur(RandomForestRegressor(n_estimators=300, min_samples_leaf=2,
                                            random_state=42, n_jobs=-1))
rf.fit(X_egitim, y_egitim)
tahmin = rf.predict(X_test)
cv_mae = -cross_val_score(rf, X, y, cv=5, scoring="neg_mean_absolute_error")

rf_metrik = {
    "model": "Random Forest",
    "MAE": round(mean_absolute_error(y_test, tahmin), 2),
    "RMSE": round(float(np.sqrt(mean_squared_error(y_test, tahmin))), 2),
    "R2": round(r2_score(y_test, tahmin), 3),
    "CV_MAE_ortalama": round(float(cv_mae.mean()), 2),
}

lr_metrik = json.loads((SONUC / "lineer_metrikler.json").read_text(encoding="utf-8"))
karsilastirma = pd.DataFrame([lr_metrik, rf_metrik])
karsilastirma.to_csv(SONUC / "model_karsilastirma.csv", index=False)
print(karsilastirma)

adlar = rf.named_steps["on_isleme"].get_feature_names_out()
onem = pd.DataFrame({"ozellik": adlar, "onem": rf.named_steps["model"].feature_importances_})
onem["ozellik"] = onem["ozellik"].str.replace("kategorik__", "").str.replace("sayisal__", "")
onem.sort_values("onem", ascending=False).head(15).to_csv(SONUC / "ozellik_onemi.csv", index=False)

if rf_metrik["MAE"] <= lr_metrik["MAE"]:
    en_iyi, ad = rf, "Random Forest"
else:
    en_iyi = pipeline_olustur(LinearRegression(), olcekle=True).fit(X_egitim, y_egitim)
    ad = "Doğrusal Regresyon"

joblib.dump(en_iyi, KLASOR / "fiyat_modeli.joblib", compress=3)
print(f"Kaydedilen model: {ad}")