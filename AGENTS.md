# AGENTS.md

Bu dosya, kira tahmin projesinde Codex, Cursor, Claude veya benzeri araclarla yapilacak tum islerin ayni standartta yurutulmesi icin hazirlanmistir.

## 1. Proje Amaci

Bu proje bir kira tahmin uygulamasidir.

Temel is akisi:

1. Kullanici ham veriyi `data/raw/` altina ekler.
2. Kullanici veriyi manuel olarak temizler.
3. Temiz veri `data/processed/` altinda hazir olduktan sonra programin geri kalani calisir.

Veri temizleme sureci otomatik zorunlu bir pipeline olarak tasarlanmamalidir. Temizleme adimlari, `tasks/` altindaki arac bagimsiz gorev dosyalari ve `templates/` altindaki sablonlarla yonlendirilir.

## 2. Proje Yapisi

| Klasor | Amac |
| --- | --- |
| `data/raw/` | Ham veri dosyalari. |
| `data/processed/` | Temizlenmis veri dosyalari. |
| `tasks/` | Arac bagimsiz gorev dosyalari. |
| `templates/` | Manuel ilerlemek isteyenler icin sablonlar. |
| `src/features/` | Ozellik uretimi kodlari. |
| `src/models/` | Modelleme, egitim, tahmin ve degerlendirme kodlari. |
| `src/app/` | Uygulama giris noktasi ve uygulama kodlari. |
| `notebooks/` | Analiz, kesif ve rehber amacli notebooklar. |

## 3. Kurallar

- Ham veriyi degistirme.
- `data/raw/` altindaki dosyalari silme, tasima veya uzerine yazma.
- Temiz veri formatini bozma.
- Temiz veri icin `CLEAN_DATA_CONTRACT.md` dosyasindaki kolon sozlesmesini esas al.
- Veri temizleme kodunu zorunlu otomasyona cevirme.
- Notebooklari analiz ve rehber amacli tut.
- Kodlari aciklamali, okunabilir ve takip edilebilir yaz.
- Minimal ve guvenli degisiklik yap.
- Gereksiz refactor yapma.
- Mevcut calismalari bozma.
- Yeni dosyalari amacina uygun klasore ekle.

## 4. Calisma Prensibi

Her ise baslamadan once:

1. Mevcut dosya yapisini oku.
2. Ilgili `tasks/` dosyasi varsa once onu incele.
3. Gorevlerde belirtilen amac, baglam, kisitlar ve done sartina uy.
4. Ham veri, temiz veri, notebook ve kaynak kod ayrimini koru.
5. Mumkun olan yerlerde moduler dosya yapisi kullan.

Kod yazarken:

- Ozellik uretimi icin `src/features/` kullan.
- Modelleme icin `src/models/` kullan.
- Uygulama girisi veya calistirma mantigi icin `src/app/` kullan.
- Program akisini `data/processed/clean_data.csv` -> `data/processed/model_data.csv` -> tahmin uygulamasi sirasi ile koru.
- Tekrarlanabilir ama zorunlu olmayan yardimci kodlar yaz.
- Karar gerektiren veri temizleme adimlarini gorev veya rapor dosyasinda acikla.

## 5. Done Tanimi

Bir is tamamlanmis sayilmak icin:

- Dosya dogru klasore yazilmis olmali.
- Gerekli cikti olusmus olmali.
- Kisa kullanim notu bulunmali.
- Ham veri korunmus olmali.
- Degisiklikler gorevin amaciyla sinirli kalmali.
