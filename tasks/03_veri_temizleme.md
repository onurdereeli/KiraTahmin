# 03 Veri Temizleme

## Amac

Ham veriye dokunmadan, kira tahmin modeli icin kullanilabilir temiz veri dosyasini hazirlamak.

## Baglam

Veri temizleme bu projede manuel kararlarla ilerleyen kontrollu bir surectir. Temizleme kararlarinin neden alindigi acikca not edilmelidir. Temiz veri `data/processed/clean_data.csv` olarak kaydedilir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. Veri kesfi ve kolon standardizasyonu ciktilarini incele.
2. `CLEAN_DATA_CONTRACT.md` dosyasindaki standart kolon adlarini temiz veri yapisina uygula.
3. Kira tutarini `price` kolonu altinda sayisal formata donustur.
4. Metrekare, oda sayisi, salon sayisi, bina yasi ve kat gibi alanlari modellemeye uygun formata getir.
5. Konum alanlarini `city`, `district` ve `neighborhood` kolonlari olarak duzenle.
6. `listing_id`, `url`, `listing_date` ve `title` alanlarini sozlesmeye uygun hale getir.
7. Eksik degerler icin uygulanacak kararlari not et.
8. Aykiri degerler icin uygulanacak kararlari not et.
9. Temizlenmis veriyi `data/processed/clean_data.csv` olarak kaydet.
10. Yapilan temizlik kararlarini kisa bir raporla belge.

## Kisitlar

- `data/raw/` altindaki dosyalari degistirme.
- Ham verinin uzerine temiz veri yazma.
- Temizleme kararlarini belgesiz birakma.
- Veri temizlemeyi kullanici kontrolunu ortadan kaldiracak zorunlu otomasyona cevirme.
- Gerekli olmayan refactor veya kod yapisi degisikligi yapma.

## Beklenen cikti

- `data/processed/clean_data.csv` temiz veri dosyasi.
- Temizleme kararlarini aciklayan kisa rapor.
- Eksik deger ve aykiri deger karar ozeti.
- Temiz verideki kolonlarin listesi.
- Sonraki dogrulama adimi icin notlar.

