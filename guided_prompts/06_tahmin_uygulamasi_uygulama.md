# 06 Tahmin Uygulamasi

## Amac

Hazirlanan modelleme surecinden sonra kullanicinin kira tahmini alabilecegi sade bir uygulama yapisini tanimlamak.

## Baglam

Tahmin uygulamasi, temiz veri ve modelleme sureci hazir olduktan sonra gelistirilir. Uygulama kodlari src/app/ altinda yer alir. Bu gorev henuz kod yazmak icin degil, uygulama davranisini ve dosya sorumluluklarini netlestirmek icindir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. Kullanici tahmin icin hangi bilgileri girecek belirle.
2. Girdi alanlarini temiz veri kolonlari ve model ozellikleriyle eslestir.
3. Tahmin ciktısinin nasil gosterilecegini tanimla.
4. Uygulama giris noktasinin src/app/ altinda nerede duracagini planla.
5. Model dosyasi veya tahmin fonksiyonunun uygulama tarafindan nasil kullanilacagini tarif et.
6. Eksik veya hatali kullanici girdileri icin temel kontrol kurallarini yaz.
7. Kisa kullanim notu hazirla.

## Kisitlar

- Ham veri dosyalarina dokunma.
- Temiz veri formatini uygulama ihtiyacina gore bozma.
- Modelleme ve uygulama sorumluluklarini gereksiz sekilde karistirma.
- Bu asamada zorunlu arayuz teknolojisi dayatma.
- Tek bir AI aracina veya tek bir editor yapisina bagimli talimat yazma.

## Beklenen cikti

- Tahmin uygulamasi davranis tanimi.
- Girdi alanlari listesi.
- Tahmin ciktısı tanimi.
- src/app/ icin dosya yerlesim onerisi.
- Kisa kullanim notu.

Bu görevi şimdi projede uygula.

Ek bağlam:
- Temiz veri dosyası: data/processed/clean_data.csv
- Model veri dosyası: data/processed/model_data.csv
- Modelleme kodu: src/models/train_model.py
- Uygulama kodu şu dosyaya yazılmalı: src/app/app.py

Uygulama talebi:
1. Uygulama, kullanıcıdan şu girdileri alsın:
   - area
   - room
   - living_room
   - age
   - floor
   - district
2. Kullanıcı girdileri modelde kullanılan gerçek özelliklerle uyumlu olsun.
3. Tahmin için veri sızıntısı içermeyen yaklaşımı kullan.
   - Yani price_per_m2 kullanılmasın
   - Model A (without_price_per_m2) esas alınsın
4. Girdi doğrulaması yap:
   - boş değer kontrolü
   - sayısal alan kontrolü
   - negatif değer kontrolü
5. Kullanıcı dostu çıktı üret:
   - tahmini kira değeri
   - kısa açıklama
6. Kodları doğrudan src/app/app.py dosyasına yaz.
7. Uygulama basit, anlaşılır ve çalıştırılabilir olsun.
8. Mümkünse terminal tabanlı sade bir arayüz kullan.
9. Gerekirse train_model.py içindeki tahmin mantığıyla uyumlu yardımcı fonksiyonlar kullan.

Önemli not:
- Uygulama ham veriyi kullanmasın
- Uygulama veri temizleme yapmasın
- Uygulama temiz veri ve modelleme mantığı hazır kabul edilerek çalışsın
- Model olarak leakage içermeyen gerçekçi modeli kullan

Beklenen çıktı:
- src/app/app.py dosyası
- kullanıcıdan giriş alıp kira tahmini üreten çalışan uygulama
- kısa kullanım notu