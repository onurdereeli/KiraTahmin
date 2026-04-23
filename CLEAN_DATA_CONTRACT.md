# Temiz Veri Sozlesmesi

Bu belge, kira tahmin projesinde programin geri kalaninin calisabilmesi icin `data/processed/` altindaki temiz veri dosyasinda bulunmasi gereken resmi kolonlari tanimlar.

Veri temizleme kodu bu belgede tanimlanmaz. Bu belge yalnizca temiz veri formatini netlestirir.

## Amac

Temiz veri sozlesmesinin amaci, veri temizleme adimindan sonra uretilen dosyanin ozellik uretimi, modelleme ve tahmin uygulamasi tarafindan ortak bir formatla kullanilmasini saglamaktir.

Programin geri kalani bu sozlesmede belirtilen kolon adlarina gore calisacak sekilde tasarlanmalidir.

## Beklenen Dosya Konumu

Temiz veri dosyasi `data/processed/` klasorunde bulunmalidir.

Onerilen dosya adi:

```text
data/processed/clean_data.csv
```

## Zorunlu Kolonlar

Temiz veri dosyasinda asagidaki kolonlar bulunmalidir:

| Kolon | Aciklama | Beklenen tip |
| --- | --- | --- |
| `listing_id` | Ilan icin tekil kimlik. | Metin veya sayi |
| `url` | Ilanin kaynak baglantisi. | Metin |
| `city` | Sehir bilgisi. | Metin |
| `district` | Ilce bilgisi. | Metin |
| `neighborhood` | Mahalle bilgisi. | Metin |
| `price` | Aylik kira tutari. | Sayi |
| `listing_date` | Ilan tarihi. | Tarih |
| `room` | Oda sayisi. | Sayi |
| `living_room` | Salon sayisi. | Sayi |
| `area` | Metrekare bilgisi. | Sayi |
| `age` | Bina yasi. | Sayi |
| `floor` | Dairenin bulundugu kat. | Sayi |
| `price_per_m2` | Metrekare basina kira. | Sayi |
| `title` | Ilan basligi. | Metin |

## Format Kurallari

- Kolon adlari bu belgede yazildigi gibi kullanilmalidir.
- `price`, `room`, `living_room`, `area`, `age`, `floor` ve `price_per_m2` sayisal isleme uygun olmalidir.
- `listing_date` tarih olarak okunabilir formatta olmalidir.
- `price_per_m2`, `price / area` mantigiyla uretilmis olmalidir.
- Ham veri dosyalari bu sozlesmeye uydurulmak icin degistirilmemelidir.
- Sozlesmeye uygun temiz veri, ham veriden ayri bir dosya olarak `data/processed/` altina kaydedilmelidir.

## Programin Bagimliligi

Ozellik uretimi, modelleme ve tahmin uygulamasi asamalari bu temiz veri formatina gore calisir.

Bu nedenle:

- Temiz veri kolon adlari keyfi olarak degistirilmemelidir.
- Programin ana girdisi sozlesmeye uygun temiz veri dosyasi olmalidir.
- Yeni kolonlar eklenebilir, ancak yukaridaki zorunlu kolonlar korunmalidir.

