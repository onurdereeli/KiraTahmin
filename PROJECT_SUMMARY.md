# Proje Ozeti

Bu proje, temiz veri uzerinden kira tahmini yapmak icin duzenlenmis teslim edilebilir bir is akisi sunar.

## Uctan Uca Akis

1. Kullanici ham veriyi `data/raw/` altina ekler.
2. Kullanici `tasks/` altindaki arac bagimsiz gorev dosyalarini izleyerek veriyi inceler, standartlastirir ve temizler.
3. Temiz veri `data/processed/clean_data.csv` olarak kaydedilir.
4. `src/features/build_features.py`, temiz veriden `data/processed/model_data.csv` dosyasini uretir.
5. `src/models/train_model.py`, `model_data.csv` uzerinden Linear Regression ve RandomForestRegressor modellerini karsilastirir.
6. `src/app/app.py`, kullanici girdilerini alarak kira tahmini verir.

## Teslim Durumu

- Klasor yapisi hazir.
- Temiz veri sozlesmesi `CLEAN_DATA_CONTRACT.md` ile tanimli.
- Gorev dosyalari arac bagimsiz formatta hazir.
- Manuel veri temizleme notebook sablonu mevcut.
- Feature engineering, model egitimi ve tahmin uygulamasi kodlari ayrik klasorlerde yer aliyor.

## Calistirma Sirasi

```powershell
python src\features\build_features.py
python src\models\train_model.py
python src\app\app.py
```

Not: Komutlarin calismasi icin once `data/processed/clean_data.csv` dosyasinin temiz veri sozlesmesine uygun sekilde hazirlanmis olmasi gerekir.

