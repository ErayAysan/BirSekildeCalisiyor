"""Seattle Airbnb gecelik fiyat tahmin uygulaması (Streamlit)."""

import sys
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

PROJE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJE / "model"))
from on_isleme import VERI, girdiyi_hazirla

MODEL_DOSYASI = PROJE / "model" / "fiyat_modeli.joblib"

st.set_page_config(page_title="Seattle Airbnb Fiyat Önerisi", page_icon="🏠")
st.title("Seattle Airbnb Gecelik Fiyat Önerisi")
st.caption("Bir Şekilde Çalışıyor · YBS305 Dönem Projesi")


@st.cache_data
def veri_yukle():
    return pd.read_csv(VERI / "fct_ilan_performans.csv")


@st.cache_resource
def model_yukle():
    return joblib.load(MODEL_DOSYASI) if MODEL_DOSYASI.exists() else None


ilanlar = veri_yukle()
model = model_yukle()

with st.form("ilan_formu"):
    st.subheader("İlan bilgileri")
    sol, sag = st.columns(2)
    mahalle_grubu = sol.selectbox("Mahalle grubu", sorted(ilanlar["mahalle_grubu"].dropna().unique()))
    oda_tipi = sag.selectbox("Oda tipi", sorted(ilanlar["oda_tipi"].unique()))
    mulk_tipi = sol.selectbox("Mülk tipi", ["Ev", "Daire", "Müstakil sıra ev", "Kondominyum", "Diğer"])
    iptal_politikasi = sag.selectbox("İptal politikası", ["Esnek", "Orta", "Katı"])
    kapasite = sol.number_input("Kapasite (kişi)", min_value=1, max_value=16, value=2)
    yatak_odasi_sayisi = sag.number_input("Yatak odası sayısı", min_value=0, max_value=10, value=1)
    super_ev_sahibi = st.checkbox("Süper ev sahibiyim")
    gonder = st.form_submit_button("Fiyat öner")

if gonder:
    if yatak_odasi_sayisi > kapasite:
        st.error("Yatak odası sayısı kapasiteden fazla olamaz.")
        st.stop()

    girdi = {
        "mahalle_grubu": mahalle_grubu, "oda_tipi": oda_tipi, "mulk_tipi": mulk_tipi,
        "kapasite": kapasite, "yatak_odasi_sayisi": yatak_odasi_sayisi,
        "iptal_politikasi": iptal_politikasi, "super_ev_sahibi": super_ev_sahibi,
    }

    if model is None:
        st.warning("Model henüz eklenmedi; geçici olarak benzer ilanların medyanı gösteriliyor.")
        tahmin = None
    else:
        tahmin = float(model.predict(girdiyi_hazirla(girdi))[0])

    benzer = ilanlar[(ilanlar["mahalle_grubu"] == mahalle_grubu) & (ilanlar["oda_tipi"] == oda_tipi)]
    medyan = float(benzer["gecelik_fiyat_usd"].median()) if len(benzer) else None
    gosterilen = tahmin if tahmin is not None else medyan

    if gosterilen is not None:
        segment = "Ekonomik" if gosterilen < 85 else ("Orta" if gosterilen < 130 else "Lüks")
        st.metric("Önerilen gecelik fiyat", f"${gosterilen:,.0f}")
        st.write(f"Fiyat segmenti: **{segment}**")

    st.subheader("Benzer ilanlar")
    if len(benzer) >= 5:
        a, b, c = st.columns(3)
        a.metric("Benzer ilan sayısı", len(benzer))
        b.metric("Medyan fiyat", f"${medyan:,.0f}")
        c.metric("Fiyat aralığı (%25–%75)",
                 f"${benzer['gecelik_fiyat_usd'].quantile(.25):,.0f} – ${benzer['gecelik_fiyat_usd'].quantile(.75):,.0f}")
    else:
        st.info("Bu mahalle ve oda tipinde yeterli ilan yok (en az 5 gerekli).")

st.divider()
st.caption("Veri: Inside Airbnb Seattle (2016) ve ABD Nüfus Bürosu ACS 2016. "
           "Tahminler yol göstericidir; gerçek piyasa koşullarını yansıtmayabilir.")