# 05 Modelleme

## Amac

Temiz ve dogrulanmis veriden uretilen model verisini kullanarak kira tahmini icin ilk modelleme surecini planlamak ve uygulamaya hazir hale getirmek.

## Baglam

Modelleme asamasi, data/processed/clean_data.csv hazirlanip src/features/build_features.py ile data/processed/model_data.csv uretildikten sonra baslar. Bu asamada amac, basit, aciklanabilir ve gelistirilebilir bir ilk model yapisi kurmaktir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. Kullanilacak model veri dosyasini belirle: data/processed/model_data.csv.
2. Hedef degiskeni belirle: price.
3. Kullanilacak sayisal ve kategorik ozellikleri listele.
4. Egitim ve test ayrimi stratejisini belirle.
5. Baslangic modeli icin sade bir model sec.
6. Degerlendirme metriklerini belirle.
7. Modelleme kodunun src/models/ altinda nasil konumlanacagini planla.
8. Ozellik hazirlama gerekiyorsa src/features/ altindaki sorumluluklari not et.
9. Model sonucunda uretilecek ciktilari belirt.

## Kisitlar

- Ham veri uzerinden model egitme.
- Dogrulanmamis temiz veri veya uretilmemis model verisiyle modelleme yapma.
- Gereksiz karmasik model secme.
- Veri temizleme kararlarini modelleme kodunun icine gizleme.
- Uygulama kodunu modelleme koduyla gereksiz sekilde karistirma.

## Beklenen cikti

- Modelleme plani.
- Kullanilacak hedef degisken ve ozellikler listesi.
- Egitim/test ayrimi ve metrik secimi.
- src/models/ icin dosya yerlesim onerisi.
- Modelleme sonrasi beklenen cikti listesi.

Bu görevi şimdi projede uygula.

Ek bağlam:
- Temiz veri dosyası: data/processed/clean_data.csv
- Model veri dosyası: data/processed/model_data.csv
- Feature engineering kodu: src/features/build_features.py
- Model kodu şu dosyaya yazılmalı: src/models/train_model.py

Uygulama talebi:
1. Önce data/processed/model_data.csv dosyasının varlığını kontrol et.
2. Eğer yoksa bunu belirt.
3. Hedef değişkeni price olarak kullan.
4. Kullanılacak özellikleri açıkça belirle.
5. district kolonunu kategorik kabul et ve uygun şekilde encode et.
6. Train/test split yap.
7. En az iki model kur:
   - Linear Regression
   - RandomForestRegressor
8. Her model için şu metrikleri hesapla:
   - MAE
   - RMSE
   - R2
9. Sonuçları karşılaştır ve terminale yazdır.
10. Kodları doğrudan src/models/train_model.py dosyasına yaz.
11. Kod çalıştırılabilir, açıklamalı ve modüler olsun.

Önemli not:
price_per_m2 değişkeni price ile doğrudan ilişkili olabilir.
Bu yüzden iki ayrı deneme yap:
- Model A: price_per_m2 olmadan
- Model B: price_per_m2 ile

Beklenen çıktı:
- src/models/train_model.py dosyası
- terminal çıktısında model metrikleri
- hangi modelin daha iyi olduğuna dair kısa yorum