# Model Kartı – Seattle Airbnb Gecelik Fiyat Tahmini 
## Amaç ve Kullanım (Eray) 
- **Amaç:** Seattle'da Airbnb'ye ilan vermek isteyen bir ev sahibine, ilanın temel özelliklerinden yola çıkarak gecelik fiyat önermek.
- **Kullanıcı:** Yeni ilan açan ya da fiyatını gözden geçirmek isteyen ev sahipleri. Tahmin bir başlangıç noktasıdır, nihai fiyatı ev sahibi belirler.
- **Girdiler:** Mahalle grubu, oda tipi, mülk tipi, iptal politikası, kapasite, yatak odası sayısı ve süper ev sahibi durumu. Bölge medyan geliri, seçilen mahalleye göre uygulama tarafından otomatik eklenir.
- **Çıktı:** Dolar cinsinden gecelik fiyat önerisi, fiyat segmenti (Ekonomik < 85 $, Orta < 130 $, Lüks) ve aynı mahalle ile oda tipindeki benzer ilanların medyanı ve %25–%75 fiyat aralığı.
- **Model:** İki algoritma karşılaştırıldı (Doğrusal Regresyon ve Random Forest); test MAE değeri daha düşük olan Random Forest seçildi ve `model/fiyat_modeli.joblib` olarak kaydedildi.
- **Kullanım yeri:** Streamlit uygulaması – https://birsekildecalisiyor-airbnb.streamlit.app
- **Kapsam dışı kullanım:** Seattle dışındaki şehirler, otel veya uzun dönem kiralama fiyatları; puan, yorum ve doluluk bilgisi yeni ilanda bulunmadığı için bu değişkenler modele bilinçli olarak alınmadı (veri sızıntısını önlemek için).
## Veri ve Etik / KVKK (Hakan) 
(doldurulacak) 
## Metrikler (Suden) 
(doldurulacak) 
## Sınırlılıklar (Zeynep) 
- Veri 2016 yılına ait; güncel fiyatları yansıtmayabilir.
- Bölge geliri, ilanların posta kodu gelirlerinin ortalamasıdır (ilan ağırlıklı); mahallenin genel nüfusunu tam temsil etmeyebilir.
- Model ortalama yaklaşık 35,5 dolar şaşıyor; çok pahalı aykırı ilanlarda hata daha büyük olabilir.
- Fotoğraf ve ayrıntılı konum gibi fiyatı etkileyebilecek özellikler modelde yok.