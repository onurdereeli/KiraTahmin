# Kolon Standardizasyonu

Bu belge, `data/raw/hepsiemlakMezitli.csv` ham veri kolonlarinin `CLEAN_DATA_CONTRACT.md` dosyasindaki resmi temiz veri kolonlarina nasil eslenecegini tanimlar.

Ham veri dosyasi degistirilmez. Bu belge yalnizca temizleme asamasinda uygulanacak kolon esleme kararlarini netlestirir.

## Ham Kolon -> Standart Kolon Esleme Tablosu

| Ham kolon | Standart kolon | Durum | Not |
| --- | --- | --- | --- |
| `listingView__card-link href` | `url` | Kullan | Ilan baglantisi olarak dogrudan kullanilir. |
| `listingView__card-link href` | `listing_id` | Turet | URL'nin son parcasi tekil ilan kimligi olarak kullanilabilir. Son parcanin yetersiz kaldigi durumda tam URL yedek kimlik olarak saklanabilir. |
| `list-view-price` | `price` | Kullan / donustur | Nokta ayracli fiyat metni sayiya donusturulur. Ornek: `23.000` -> `23000`. |
| `list-view-date` | `listing_date` | Kullan / donustur | `dd/MM/yyyy` formatindan tarih tipine donusturulur. |
| `celly` | `room` | Turet | `3 + 1` benzeri degerlerden ilk sayi alinir. |
| `celly` | `living_room` | Turet | `3 + 1` benzeri degerlerden ikinci sayi alinir. Bu veri kaynaginda ayrica `3 + 0` goruluyor. |
| `celly 2` | `area` | Kullan / donustur | `m²` ifadesi temizlenip sayiya donusturulur. |
| `celly 3` | `age` | Kullan / donustur | `Yaşında` metni temizlenir. `Sıfır Bina` icin `0` degeri onerilir. |
| `celly 4` | `floor` | Kullan / donustur | Sayisal kat bilgileri ayrilir. `Ara Kat`, `Yüksek Giriş`, `En Üst Kat`, `Zemin`, `Giriş Katı`, `Bahçe Katı`, `Kot 3` gibi ifadeler icin acik kural gerekir. |
| `list-view-location` | `city` | Turet | `/` ayraci ile ilk parca. Mevcut veride `Mersin`. |
| `list-view-location` | `district` | Turet | `/` ayraci ile ikinci parca. Mevcut veride `Mezitli`. |
| `list-view-location` | `neighborhood` | Turet | `/` ayraci ile ucuncu parca. Ornek: `Merkez Mah.` |
| `list-view-header` | `title` | Kullan | Ilan basligi olarak dogrudan kullanilir. |
| `list-view-price` + `celly 2` | `price_per_m2` | Turet | Temizlenmis `price / area` ile uretilir. |

## Kullanilacak Kolonlar

Temiz veri tarafinda korunmasi gereken ve `CLEAN_DATA_CONTRACT.md` ile uyumlu kolonlar:

1. `listing_id`
2. `url`
3. `city`
4. `district`
5. `neighborhood`
6. `price`
7. `listing_date`
8. `room`
9. `living_room`
10. `area`
11. `age`
12. `floor`
13. `price_per_m2`
14. `title`

## Haric Tutulacak Kolonlar

| Ham kolon | Karar | Gerekce |
| --- | --- | --- |
| `spec-label` | Haric tut | Sayfa veya galeri sirasi gibi scrape artigi gorunuyor; kira tahminine dogrudan katkisi belirsiz. |
| `photo-count` | Simdilik haric tut | Potansiyel ek ozellik olabilir, ancak temiz veri sozlesmesinde zorunlu degil ve ilk surum icin gerekli degil. |
| `left` | Simdilik haric tut | Mevcut veri agirlikla `Kiralık Daire`, az sayida `Kiralık Villa` ve `Kiralık Yazlık` iceriyor. Filtreleme karari verilirse tekrar degerlendirilebilir. |
| `he-lazy-image src` | Haric tut | Gorsel URL'i; ilk modelleme icin gerekli degil. Ayrica eksik deger var. |
| `he-lazy-image src 2` | Haric tut | Ek gorsel URL'i ve buyuk oranda eksik. |
| `listing-card--owner-info__firm-name` | Haric tut | Firma adi cok eksik ve ilk model icin gerekli degil. |
| `he-icon href` | Haric tut | Modelleme icin anlamsiz gorunen scrape artigi alan. |
| `text-ellipsis` | Haric tut | Buyuk oranda eksik ve analitik degeri dusuk. |

## Birden Fazla Kolondan Turetilecek Alanlar

- `price_per_m2`: `price / area`

## Tek Kolondan Birden Fazla Alana Ayrilacak Alanlar

- `list-view-location`: `city`, `district`, `neighborhood`
- `celly`: `room`, `living_room`
- `listingView__card-link href`: `url`, `listing_id`

## Belirsiz Kolonlar ve Acik Sorular

- `floor` kolonu sayisal olmayan degerler iceriyor. `Ara Kat`, `Yüksek Giriş`, `En Üst Kat`, `Zemin`, `Giriş Katı`, `Bahçe Katı`, `Kot 3` icin donusum kurali temizlik raporunda gerekceli yazilmalidir.
- `listing_id` icin URL'nin son parcasi genelde yeterli gorunuyor; yine de bazi kaynaklarda tam URL saklamak daha guvenli olabilir.
- `left` kolonu sozlesmede zorunlu degil. Ancak `Villa` ve `Yazlık` kayitlarinin modelleme disinda tutulup tutulmayacagi veri temizleme asamasinda netlestirilmelidir.
- `title` alanindan `eşyalı`, `kombi`, `doğalgaz`, `havuzlu`, `deniz manzaralı` gibi ikincil ozellikler turetilebilir. Bu alanlar sozlesmede zorunlu degil ama ozellik uretimi asamasinda degerli olabilir.
- Fiyat kolonu icinde cok yuksek degerli ilanlar var. Bunlar veri girisi hatasi mi, luks segment mi, temizlik asamasinda kontrol edilmelidir.

## Hedef Kolon Semasi Taslagi

```text
listing_id,url,city,district,neighborhood,price,listing_date,room,living_room,area,age,floor,price_per_m2,title
```
