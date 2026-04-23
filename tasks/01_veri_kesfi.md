# 01 Veri Kesfi

## Amac

Ham veri dosyalarini degistirmeden incelemek ve kira tahmin projesi icin veri yapisini anlamak.

## Baglam

Ham veri `data/raw/` klasorunde bulunur. Bu asamada veri temizleme, kolon donusturme veya modelleme yapilmaz. Amac, verinin hangi dosyalardan, hangi kolonlardan ve hangi sorunlardan olustugunu ortaya koymaktir.

Bu gorev Codex, Cursor, Claude veya benzeri araclarla kullanilabilecek arac bagimsiz bir talimattir.

## Yapilacaklar

1. `data/raw/` klasorundeki ham veri dosyalarini listele.
2. Her dosyanin formatini belirle.
3. Her dosyadaki kolonlari incele.
4. Kira tahmini icin muhtemel hedef kolonu belirle.
5. Konum, metrekare, oda sayisi, bina yasi, kat, isitma tipi ve esya durumu gibi aday ozellikleri not et.
6. Eksik deger, tekrar eden kayit, aykiri deger ve tutarsiz format gibi belirgin veri sorunlarini listele.
7. Veri temizleme asamasinda dikkat edilmesi gereken noktalar icin kisa not hazirla.

## Kisitlar

- `data/raw/` altindaki ham veri dosyalarini degistirme.
- Ham veri dosyalarini silme, tasima veya uzerine yazma.
- Bu asamada temiz veri uretme.
- Bu asamada modelleme veya tahmin kodu yazma.
- Varsayimlari acikca belirt.

## Beklenen cikti

- Ham veri dosyalari listesi.
- Kolon ve veri tipi ozeti.
- Aday hedef degisken ve aday ozellikler listesi.
- Veri kalitesi sorunlari listesi.
- Sonraki temizlik adimi icin kisa not.

