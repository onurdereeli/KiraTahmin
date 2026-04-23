# 05 Modelleme

## Amac

Temiz ve dogrulanmis veriden uretilen model verisini kullanarak kira tahmini icin ilk modelleme surecini planlamak ve uygulamaya hazir hale getirmek.

## Baglam

Modelleme asamasi, `data/processed/clean_data.csv` hazirlanip `src/features/build_features.py` ile `data/processed/model_data.csv` uretildikten sonra baslar. Bu asamada amac, basit, aciklanabilir ve gelistirilebilir bir ilk model yapisi kurmaktir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. Kullanilacak model veri dosyasini belirle: `data/processed/model_data.csv`.
2. Hedef degiskeni belirle: `price`.
3. Kullanilacak sayisal ve kategorik ozellikleri listele.
4. Egitim ve test ayrimi stratejisini belirle.
5. Baslangic modeli icin sade bir model sec.
6. Degerlendirme metriklerini belirle.
7. Modelleme kodunun `src/models/` altinda nasil konumlanacagini planla.
8. Ozellik hazirlama gerekiyorsa `src/features/` altindaki sorumluluklari not et.
9. Model sonucunda uretilecek ciktilari belirt.

## Kisitlar

- Ham veri uzerinden model egitme.
- Dogrulanmamis temiz veri veya uretilmemis model verisiyle modelleme yapma.
- Gereksiz karmasik model secme.
- Veri temizleme kararlarini modelleme kodunun icine gizleme.
- Uygulama kodunu modelleme koduyla gereksiz sekilde karistirma.

## Beklenen cikti

- Modelleme plani.
- Kullanilacak hedef degisken ve ozellikler listesi.
- Egitim/test ayrimi ve metrik secimi.
- `src/models/` icin dosya yerlesim onerisi.
- Modelleme sonrasi beklenen cikti listesi.

