# 🏠 Kira Tahmin Uygulaması

## 🔥 Proje Tanımı

Bu proje, kullanıcıların ham emlak verisini alıp manuel veri temizleme, özellik üretimi ve modelleme adımlarını uygulayarak kira tahmini yapabileceği bir veri bilimi pipeline’ıdır.

Amaç sadece model kurmak değil, veri temizleme sürecini de öğretmektir.

---

## ⚡ Kurulum (ZIP ile)

1. GitHub sayfasında **Code → Download ZIP** seç
2. ZIP dosyasını indir
3. ZIP’i bilgisayarında bir klasöre çıkar
4. Klasörü aç

---

## 🧪 Ortam Kurulumu

```bash
python -m venv .venv

Windows
.venv\Scripts\activate

Mac / Linux
source .venv/bin/activate

pip install -r requirements.txt

## 1. Proje Amaci

Bu projenin amaci, temizlenmis emlak verisi kullanarak kira tahmini yapabilecek duzenli bir uygulama yapisi olusturmaktir.

Projeyi kullanan kisi once ham veriyi ekler, sonra veriyi manuel olarak temizler. Temiz veri hazir olduktan sonra programin geri kalan kismi, yani ozellik uretimi, modelleme ve uygulama adimlari calistirilir.

Bu proje tek bir AI aracina bagimli degildir. `tasks/` klasorundeki gorev dosyalari Codex, Cursor, Claude ve benzeri araclarla kullanilabilecek sekilde tasarlanmistir.

## 2. Projenin Calisma Mantigi

Proje uc ana asamadan olusur:

1. Ham veri projeye eklenir.
2. Veri, gorev dosyalari ve sablonlar yardimiyla manuel olarak temizlenir.
3. Temiz veri hazir olduktan sonra uygulama kodlari calistirilir.

Veri temizleme otomatik ve zorunlu bir pipeline degildir. Temizleme sureci kontrollu, aciklanabilir ve kullanici tarafindan yonetilen bir adim olarak tasarlanmistir.

## 3. Ham Veri Nereye Eklenir?

Ham veri dosyalari `data/raw/` klasorune eklenir.

Bu klasordeki dosyalar orijinal veri kaynagini temsil eder. Bu nedenle ham veri dosyalari silinmemeli, degistirilmemeli ve uzerine yazilmamalidir.

Ornek:

```text
data/raw/kira_ilanlari.csv
```

## 4. Temiz Veri Nedir?

Temiz veri, modelleme ve tahmin islemleri icin kullanilabilir hale getirilmis veridir.

Temiz veri:

- Eksik veya hatali alanlari kontrol edilmis,
- Kolon adlari anlasilir hale getirilmis,
- Kira, metrekare ve oda sayisi gibi alanlari uygun formata donusturulmus,
- Modelleme icin gerekli kolonlari iceren veridir.

Ham veri korunur; temiz veri ayri bir cikti olarak uretilir.

## 5. Veri Nasil Temizlenir?

Veri temizleme islemi manuel olarak ilerler.

Once `tasks/` klasorundeki gorev dosyalari takip edilir:

- `tasks/01_veri_kesfi.md`: Ham veri yapisi ve veri kalitesi incelenir.
- `tasks/02_kolon_standardizasyonu.md`: Ham kolonlar resmi temiz veri kolonlarina eslenir.
- `tasks/03_veri_temizleme.md`: Temiz veri manuel kararlarla hazirlanir.
- `tasks/04_veri_dogrulama.md`: Temiz veri sozlesmeye gore kontrol edilir.
- `tasks/05_modelleme.md`: Modelleme adimlari planlanir.
- `tasks/06_tahmin_uygulamasi.md`: Tahmin uygulamasi davranisi netlestirilir.

Istenirse `templates/` klasorundeki sablonlar kullanilarak manuel ilerlenebilir:

- `templates/data_inventory_report.md`
- `templates/cleaning_report.md`
- `templates/model_plan.md`
- `templates/common_task_prompt.md`
- `templates/VeriAyikla_template.ipynb`

Notebook ile manuel ilerlemek isteyenler `templates/VeriAyikla_template.ipynb` sablonunu kullanabilir. Analiz ve rehber notlari ise `notebooks/` klasorunde tutulabilir.

## 6. Temiz Veri Nereye Kaydedilir?

Temizlenmis veri dosyalari `data/processed/` klasorune kaydedilir.

Ornek:

```text
data/processed/clean_data.csv
```

Ham veri `data/raw/` altinda kalir. Temiz veri ise yeni bir dosya olarak `data/processed/` altina yazilir.

## 7. Temiz Veri Icin Beklenen Kolonlar Nelerdir?

Temiz veri dosyasi, projenin resmi temiz veri sozlesmesine uymalidir. Programin geri kalani `data/processed/` altindaki temiz veriyi bu kolon adlarina gore okuyacak ve calisacaktir.

Ayrintili sozlesme icin `CLEAN_DATA_CONTRACT.md` dosyasina bakilabilir.

| Kolon | Aciklama |
| --- | --- |
| `listing_id` | Ilan icin tekil kimlik. |
| `url` | Ilanin kaynak baglantisi. |
| `city` | Sehir bilgisi. |
| `district` | Ilce bilgisi. |
| `neighborhood` | Mahalle bilgisi. |
| `price` | Aylik kira tutari. |
| `listing_date` | Ilan tarihi. |
| `room` | Oda sayisi. |
| `living_room` | Salon sayisi. |
| `area` | Metrekare bilgisi. |
| `age` | Bina yasi. |
| `floor` | Dairenin bulundugu kat. |
| `price_per_m2` | Metrekare basina kira. |
| `title` | Ilan basligi. |

Resmi temiz veri kolonlari:

- `listing_id`
- `url`
- `city`
- `district`
- `neighborhood`
- `price`
- `listing_date`
- `room`
- `living_room`
- `area`
- `age`
- `floor`
- `price_per_m2`
- `title`

## 8. Programin Geri Kalani Nasil Calistirilir?

Temiz veri hazirlandiktan sonra programin geri kalan kismi `src/` klasoru altindaki kodlarla ilerler.

Gerekli Python paketleri:

```powershell
pip install -r requirements.txt
```

Beklenen kod yerlesimi:

- `src/features/`: Ozellik uretimi ve veri hazirlama kodlari
- `src/models/`: Model egitimi, tahmin ve degerlendirme kodlari
- `src/app/`: Uygulama giris noktasi

Bu asamada temel beklenti, `data/processed/` altindaki temiz veri dosyasinin okunmasi ve modelleme surecinin bu veri uzerinden calistirilmasidir.

Programin geri kalani temiz veri sozlesmesinde tanimlanan kolon adlarini bekler. Bu nedenle temiz veri dosyasinda kolon adlari degistirilmemeli ve sozlesme disi bir format ana girdi olarak kullanilmamalidir.

## 9. Ornek Kullanim Akisi

1. Ham veri dosyasini `data/raw/` klasorune ekle.
2. `tasks/01_veri_kesfi.md` dosyasindaki adimlari takip ederek ham veriyi incele.
3. `templates/data_inventory_report.md` sablonuyla envanter raporu hazirla.
4. `tasks/02_kolon_standardizasyonu.md` dosyasiyla kolon eslemesini netlestir.
5. `tasks/03_veri_temizleme.md` dosyasindaki adimlari takip ederek veriyi temizle.
6. Temizlenmis dosyayi `data/processed/clean_data.csv` olarak kaydet.
7. `tasks/04_veri_dogrulama.md` ile temiz veri sozlesmesini kontrol et.
8. `src/features/build_features.py` ile `data/processed/model_data.csv` dosyasini uret.
9. `src/models/train_model.py` ile modeli egit ve performans metriklerini incele.
10. `src/app/app.py` ile kullanici girdilerinden kira tahmini al.

Bu yapi sayesinde proje duzenli, izlenebilir ve odev teslimine uygun sekilde ilerletilebilir.
