# Ham Veri Envanter Raporu

## Dosyalar

| Dosya | Format | Satir | Kolon | Not |
| --- | --- | ---: | ---: | --- |
| `data/raw/hepsiemlak.csv` | CSV | 192 | 16 | Hepsiemlak ilan verisi. Ham dosya degistirilmedi. |

## Kolon Ozeti

| Ham kolon | Eksik deger | Ornek / anlam |
| --- | ---: | --- |
| `listingView__card-link href` | 0 | Ilan URL'i. |
| `spec-label` | 1 | Sayfa/ilan sira bilgisi gibi gorunuyor. |
| `photo-count` | 1 | Fotograf sayisi. |
| `list-view-price` | 0 | Kira fiyati. Ornek: `27.000`. |
| `list-view-date` | 0 | Ilan tarihi. Ornek: `20/04/2026`. |
| `celly` | 0 | Oda bilgisi. Ornek: `3 + 1`. |
| `celly 2` | 0 | Metrekare. Ornek: `160 m²`. |
| `celly 3` | 0 | Bina yasi. Ornek: `30 Yasinda`, `Sifir Bina`. |
| `celly 4` | 0 | Kat bilgisi. Ornek: `2. Kat`, `Yuksek Giris`. |
| `list-view-header` | 0 | Ilan basligi. |
| `list-view-location` | 0 | Konum. Ornek: `Mersin / Yenisehir / Pirireis Mah.` |
| `he-lazy-image src` | 17 | Gorsel veya logo URL'i. |
| `listing-card--owner-info__firm-name` | 140 | Firma adi. Cok eksik. |
| `he-lazy-image src 2` | 148 | Ek gorsel URL'i. Cok eksik. |
| `he-icon href` | 148 | Ikon/nesne bilgisi. Model icin gerekli gorunmuyor. |
| `text-ellipsis` | 148 | Ek metin/uyelik bilgisi. Model icin gerekli gorunmuyor. |

## Aday Hedef Degisken

- Kira alani: `list-view-price`
- Temiz veri karsiligi: `price`
- Format: Nokta ayracli metin fiyat. Ornek: `27.000`
- Not: Sayisal degere donusturulmeli. Gozlenen aralik yaklasik `12.000` - `720.000`.

## Aday Ozellikler

| Temiz veri kolonu | Kaynak kolon | Not |
| --- | --- | --- |
| `listing_id` | `listingView__card-link href` | URL'den turetilebilir veya URL ile birlikte tekil kimlik olarak kullanilabilir. |
| `url` | `listingView__card-link href` | Ilan linki. |
| `city` | `list-view-location` | Tum orneklerde `Mersin`. |
| `district` | `list-view-location` | Tum orneklerde `Yenisehir`. |
| `neighborhood` | `list-view-location` | 22 farkli mahalle gorundu. |
| `price` | `list-view-price` | Hedef degisken. |
| `listing_date` | `list-view-date` | Tarih formatina donusturulmeli. |
| `room` | `celly` | `3 + 1` gibi alanlardan ilk sayi. |
| `living_room` | `celly` | `3 + 1` gibi alanlardan ikinci sayi. |
| `area` | `celly 2` | `m²` temizlenmeli. Gozlenen aralik yaklasik `35` - `350`. |
| `age` | `celly 3` | `Sifir Bina` degeri `0` olarak yorumlanabilir. Gozlenen aralik yaklasik `0` - `45`. |
| `floor` | `celly 4` | Sayisal ve kategorik kat ifadeleri birlikte var. |
| `price_per_m2` | `price`, `area` | Temizlik sonrasi `price / area` olarak uretilebilir. |
| `title` | `list-view-header` | Ilan basligi. |

## Veri Kalitesi Notlari

- Eksik degerler: Ana modelleme kolonlarinda eksik gorunmuyor; firma ve ek gorsel kolonlari cok eksik.
- Tekrarlanan kayitlar: `listingView__card-link href` uzerinden tekrar eden URL bulunmadi.
- Tutarsiz formatlar: `celly`, `celly 3` gibi kolonlarda satir ici bosluk ve yeni satir karakterleri var.
- Kat bilgisi: `Yuksek Giris`, `Giris Kati`, `Ara Kat`, `Zemin`, `En Ust Kat` gibi sayisal olmayan ifadeler var.
- Oda bilgisi: Cogunluk `1+1`, `2+1`, `3+1`; ayrica `Studyo` gibi ozel ifade var.
- Konum: `city / district / neighborhood` biciminde ayrilabilir; mevcut veride sehir `Mersin`, ilce `Yenisehir`.
- Aykiri deger: En yuksek kira `720.000` oldugu icin temizlikte kontrol edilmeli.

## Temizlik Icin Oneriler

- `CLEAN_DATA_CONTRACT.md` dosyasindaki kolon adlari hedef alinmali.
- Ham veri dosyasi degistirilmemeli; temiz veri `data/processed/clean_data.csv` olarak uretilmeli.
- `list-view-price` sayisal `price` kolonuna donusturulmeli.
- `celly` kolonundan `room` ve `living_room` ayrilmali.
- `celly 2` kolonundan sayisal `area` uretilmeli.
- `celly 3` kolonunda `Sifir Bina` gibi ifadeler icin acik karar verilmeli.
- `celly 4` kolonundaki kategorik kat ifadeleri temizlik raporunda gerekcelendirilerek donusturulmeli.
- `price_per_m2`, temizlenmis `price` ve `area` ile uretilmeli.

