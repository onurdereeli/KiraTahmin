# 04 Veri Dogrulama

## Amac

`data/processed/` altindaki temiz verinin modelleme icin uygun, tutarli ve beklenen formata yakin oldugunu kontrol etmek.

## Baglam

Temiz veri hazirlandiktan sonra modelleme asamasina gecmeden once temel kalite kontrolleri yapilmalidir. Bu gorev, temiz veri dosyasinin beklenen kolonlari, veri tiplerini ve temel deger araliklarini tasiyip tasimadigini kontrol etmek icindir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. `data/processed/clean_data.csv` dosyasinin varligini kontrol et.
2. Temiz veri sozlesmesindeki zorunlu kolonlarin varligini kontrol et: `listing_id`, `url`, `city`, `district`, `neighborhood`, `price`, `listing_date`, `room`, `living_room`, `area`, `age`, `floor`, `price_per_m2`, `title`.
3. Modelleme icin kritik kolonlari kontrol et: `price`, `district`, `area`, `room`, `living_room`, `age`, `floor`.
4. Sayisal kolonlarin sayisal formata uygun olup olmadigini kontrol et.
5. Kategorik kolonlarda bos, anlamsiz veya tutarsiz degerleri not et.
6. Kira ve metrekare gibi alanlarda belirgin aykiri degerleri kontrol et.
7. Tekrar eden kayitlari kontrol et.
8. Dogrulama sonucunda modelleme icin uygunluk notu hazirla.

## Kisitlar

- Ham veri dosyalarina dokunma.
- Temiz veri formatini gereksiz yere degistirme.
- Dogrulama sirasinda buyuk kapsamli temizlik veya refactor yapma.
- Belirsiz durumlarda otomatik karar vermek yerine rapora not dus.
- Bu asamada model egitimi yapma.

## Beklenen cikti

- Temiz veri dogrulama ozeti.
- Eksik kolonlar veya sorunlu kolonlar listesi.
- Veri tipi ve deger araligi kontrol notlari.
- Modellemeye gecilip gecilemeyecegine dair kisa karar.
- Gerekirse duzeltme onerileri.
