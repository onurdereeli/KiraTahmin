# Gorev 02: Manuel Veri Temizleme

## Amac

Ham veriye dokunmadan, temizleme kararlarini kontrollu sekilde uygula ve temizlenmis ciktıyı `data/processed/` altina kaydet.

## Kurallar

- `data/raw/` altindaki dosyalar degistirilmez.
- Temizleme otomatik varsayimlarla yapilmaz; her karar not edilir.
- Kayit silme, deger doldurma ve tip donusumu gibi kararlar gerekcelendirilir.
- Cikti dosyalari `data/processed/` altina yazilir.

## Yapilacaklar

1. Ham veri envanter raporunu oku.
2. Kolon adlarini standartlastirma ihtiyacini belirle.
3. Hedef degisken olan kira alanini sayisal ve tutar olarak kullanilabilir hale getir.
4. Konum alanlarini mahalle, ilce, il gibi modellemeye uygun parcalara ayirmayi degerlendir.
5. Metrekare, oda sayisi, bina yasi, kat ve benzeri alanlarda tip donusumu kurallarini yaz.
6. Aykiri degerler icin ne yapilacagini not et.
7. Temizlenmis veri ciktısını `data/processed/` altina kaydet.

## Cikti

- Temizlenmis veri dosyasi: `data/processed/`
- Temizleme karar raporu: `templates/cleaning_report.md` formatinda

