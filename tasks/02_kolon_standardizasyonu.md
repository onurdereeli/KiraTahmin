# 02 Kolon Standardizasyonu

## Amac

Ham verideki kolon adlarini kira tahmin projesinde kullanilabilecek anlasilir ve tutarli bir kolon yapisina eslemek.

## Baglam

Farkli veri kaynaklarinda ayni bilgi farkli kolon adlariyla gelebilir. Bu gorev, ham veriyi degistirmeden hangi kolonun temiz veri tarafinda hangi standart ada karsilik gelecegini belirlemek icindir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. Veri kesfi ciktisinda belirlenen kolonlari incele.
2. Kira tahmini icin gerekli kolonlari belirle.
3. Her ham veri kolonunu uygun standart kolon adiyla eslestir.
4. Gereksiz veya modelleme icin kullanilmayacak kolonlari not et.
5. Birden fazla kolondan turetilecek alanlari belirt.
6. Standart kolon adlari icin `CLEAN_DATA_CONTRACT.md` dosyasindaki isimleri esas al.
7. Kolon esleme tablosu hazirla.

## Kisitlar

- Ham veri dosyalarini degistirme.
- Kolon standardizasyonunu otomatik zorunlu bir pipeline haline getirme.
- Belirsiz kolonlar icin kesin karar vermek yerine not dus.
- Temiz veri formatini gereksiz kolonlarla karmasiklastirma.
- Bu asamada model egitimi veya tahmin uygulamasi yazma.

## Beklenen cikti

- Ham kolon adi ve standart kolon adi esleme tablosu.
- Kullanilacak kolonlar listesi.
- Haric tutulacak kolonlar listesi.
- Belirsiz kolonlar ve acik sorular listesi.
- `CLEAN_DATA_CONTRACT.md` ile uyumlu hedef kolon semasi taslagi.
