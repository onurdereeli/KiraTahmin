# Tahmin Uygulamasi

Bu klasor terminal tabanli basit kira tahmin uygulamasini icerir.

## Girdi Alanlari

Uygulama kullanicidan su alanlari ister:

- `area`
- `room`
- `living_room`
- `age`
- `floor`
- `district`

Uygulama bu girdilerden `total_rooms` ve `is_new_building` ozelliklerini kendi uretir.

## Model Yaklasimi

Tahmin uygulamasi veri sizintisi olusturmamak icin `price_per_m2` kullanmaz.

Uygulama Model A yaklasimini esas alir:

```text
area,room,living_room,total_rooms,age,floor,is_new_building,district
```

## Calistirma

Proje kok dizininden:

```powershell
python src\app\app.py
```

Uygulamanin calismasi icin once `data/processed/model_data.csv` dosyasi hazir olmalidir.

