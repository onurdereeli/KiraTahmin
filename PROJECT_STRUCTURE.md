# Proje Yerlesim Haritasi

Bu belge, dosyalarin projede nerede duracagini netlestirir.

## Ana Klasorler

| Yol | Amac | Not |
| --- | --- | --- |
| `data/raw/` | Ham veri | Dosyalara dokunulmaz, uzerine yazilmaz. |
| `data/processed/` | Temizlenmis veri | Manuel temizlik sonrasi ciktılar burada tutulur. |
| `tasks/` | Gorev dosyalari | Arac bagimsiz, uygulanabilir is metinleri. |
| `templates/` | Sablonlar | Prompt, kontrol listesi ve rapor formatlari. |
| `src/features/` | Ozellik uretimi | Model oncesi veri donusum kodlari. |
| `src/models/` | Model kodlari | Egitim, tahmin, metrik ve model kaydi. |
| `src/app/` | Uygulama kodlari | CLI, API veya arayuz giris noktasi. |
| `notebooks/` | Defterler | Kesifsel analiz ve deneyler. |

## Mevcut Dosya Durumu

Bu duzenleme yapildiginda proje klasorunde tasinacak mevcut dosya bulunamadi. Bu nedenle veri kaybi riski olusturacak tasima yapilmadi.

Yeni dosya eklendikce su kurallar izlenmelidir:

- `.csv`, `.xlsx`, `.json`, `.parquet` gibi ham kaynak dosyalari: `data/raw/`
- Temizlenmis veri dosyalari: `data/processed/`
- `.ipynb` dosyalari: `notebooks/`
- Model egitim dosyalari: `src/models/`
- Ozellik hazirlama dosyalari: `src/features/`
- Uygulama giris dosyalari: `src/app/`
- Araclara verilecek is tarifleri: `tasks/`
- Tekrar kullanilabilir metinler: `templates/`

## Onerilen Is Akisi

1. Ham veriyi `data/raw/` altina ekle.
2. `tasks/01_raw_data_inventory.md` gorevini uygula.
3. `tasks/02_manual_data_cleaning.md` gorevini uygula.
4. Temizlenmis ciktıyı `data/processed/` altina kaydet.
5. `tasks/03_feature_and_model_plan.md` goreviyle modelleme adimlarini netlestir.
6. Kodlari `src/features/`, `src/models/` ve `src/app/` altinda gelistir.

