from __future__ import annotations

import re
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "hepsiemlakMezitli.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "clean_data.csv"
REPORT_PATH = PROJECT_ROOT / "data" / "processed" / "cleaning_report.md"

OUTPUT_COLUMNS = [
    "listing_id",
    "url",
    "city",
    "district",
    "neighborhood",
    "price",
    "listing_date",
    "room",
    "living_room",
    "area",
    "age",
    "floor",
    "price_per_m2",
    "title",
]

DROP_PROPERTY_TYPES = {"Kiralık Villa", "Kiralık Yazlık"}


def normalize_text(value: object) -> str | None:
    if pd.isna(value):
        return None

    text = str(value).replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text or None


def extract_digits(value: object) -> int | None:
    text = normalize_text(value)
    if text is None:
        return None

    digits = re.sub(r"[^0-9]", "", text)
    if not digits:
        return None

    return int(digits)


def parse_listing_id(url: object) -> str | None:
    text = normalize_text(url)
    if text is None:
        return None

    return text.rstrip("/").split("/")[-1]


def parse_location(value: object) -> tuple[str | None, str | None, str | None]:
    text = normalize_text(value)
    if text is None:
        return None, None, None

    parts = [part.strip() for part in text.split("/")]
    parts = [part for part in parts if part]

    city = parts[0] if len(parts) > 0 else None
    district = parts[1] if len(parts) > 1 else None
    neighborhood = parts[2] if len(parts) > 2 else None
    return city, district, neighborhood


def parse_room_counts(value: object) -> tuple[int | None, int | None]:
    text = normalize_text(value)
    if text is None:
        return None, None

    compact = re.sub(r"\s+", "", text)
    match = re.fullmatch(r"(\d+)\+(\d+)", compact)
    if not match:
        return None, None

    return int(match.group(1)), int(match.group(2))


def parse_age(value: object) -> int | None:
    text = normalize_text(value)
    if text is None:
        return None

    lowered = text.casefold()
    if lowered == "sıfır bina":
        return 0

    match = re.search(r"(\d+)", text)
    if not match:
        return None

    return int(match.group(1))


def parse_floor(value: object) -> float | None:
    text = normalize_text(value)
    if text is None:
        return None

    match = re.fullmatch(r"(\d+)\.\s*Kat", text)
    if match:
        return float(match.group(1))

    normalized = text.casefold()
    if normalized in {"zemin", "giriş katı", "bahçe katı"}:
        return 0.0
    if normalized == "yüksek giriş":
        return 0.5
    if normalized == "kot 3":
        return 3.0
    if normalized in {"ara kat", "en üst kat"}:
        return None

    return None


def build_clean_data(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    working_df = raw_df.copy()

    original_count = len(working_df)
    non_apartment_mask = working_df["left"].isin(DROP_PROPERTY_TYPES)
    non_apartment_count = int(non_apartment_mask.sum())
    working_df = working_df.loc[~non_apartment_mask].copy()

    working_df["listing_id"] = working_df["listingView__card-link href"].map(parse_listing_id)
    working_df["url"] = working_df["listingView__card-link href"].map(normalize_text)
    working_df["title"] = working_df["list-view-header"].map(normalize_text)
    working_df["price"] = working_df["list-view-price"].map(extract_digits)
    working_df["listing_date"] = pd.to_datetime(
        working_df["list-view-date"].map(normalize_text),
        format="%d/%m/%Y",
        errors="coerce",
    ).dt.strftime("%Y-%m-%d")

    location_parts = working_df["list-view-location"].map(parse_location)
    working_df["city"] = location_parts.map(lambda parts: parts[0])
    working_df["district"] = location_parts.map(lambda parts: parts[1])
    working_df["neighborhood"] = location_parts.map(lambda parts: parts[2])

    room_parts = working_df["celly"].map(parse_room_counts)
    working_df["room"] = room_parts.map(lambda parts: parts[0])
    working_df["living_room"] = room_parts.map(lambda parts: parts[1])

    working_df["area"] = working_df["celly 2"].map(extract_digits)
    working_df["age"] = working_df["celly 3"].map(parse_age)
    working_df["floor"] = working_df["celly 4"].map(parse_floor)

    working_df["price_per_m2"] = (
        working_df["price"].astype("Float64") / working_df["area"].astype("Float64")
    ).round(2)

    clean_df = working_df[OUTPUT_COLUMNS].copy()

    numeric_int_columns = ["price", "room", "living_room", "area", "age"]
    for column in numeric_int_columns:
        clean_df[column] = clean_df[column].astype("Int64")

    clean_df["floor"] = clean_df["floor"].astype("Float64")
    clean_df["price_per_m2"] = clean_df["price_per_m2"].astype("Float64")

    critical_columns = [
        "listing_id",
        "url",
        "city",
        "district",
        "neighborhood",
        "price",
        "listing_date",
        "room",
        "living_room",
        "area",
        "age",
        "title",
    ]
    invalid_mask = clean_df[critical_columns].isna().any(axis=1)
    invalid_count = int(invalid_mask.sum())
    clean_df = clean_df.loc[~invalid_mask].copy()

    stats = {
        "original_rows": original_count,
        "non_apartment_rows_dropped": non_apartment_count,
        "invalid_rows_dropped": invalid_count,
        "clean_rows": len(clean_df),
        "floor_missing_count": int(clean_df["floor"].isna().sum()),
        "high_price_rows": int((clean_df["price"] >= 100000).sum()),
        "duplicate_listing_id_rows": int(clean_df["listing_id"].duplicated().sum()),
    }
    return clean_df, stats


def build_report(clean_df: pd.DataFrame, stats: dict[str, int]) -> str:
    columns_text = ", ".join(clean_df.columns.tolist())
    return f"""# Veri Temizleme Raporu

## Kullanilan Ham Veri

- Dosya: `data/raw/hepsiemlakMezitli.csv`
- Tarih: 2026-04-23
- Not: Ham veri degistirilmedi. Temiz veri ayri olarak `data/processed/clean_data.csv` altina yazildi.

## Uretilen Temiz Veri

- Dosya: `data/processed/clean_data.csv`
- Satir sayisi: {stats["clean_rows"]}
- Kolon sayisi: {clean_df.shape[1]}
- Kolonlar: `{columns_text}`

## Temizleme Kararlari

| Alan | Karar | Gerekce |
| --- | --- | --- |
| `listing_id` | URL son parcasi kullanildi | Kayitlar icin kisa ve tekil kimlik sagliyor. |
| `price` | Sadece rakamlar korunup sayiya cevrildi | `23.000` gibi metin fiyatlari modellemeye uygun hale getirmek icin. |
| `listing_date` | `YYYY-MM-DD` formatina cevrildi | Tarih alanini tutarli ve okunabilir yapmak icin. |
| `room`, `living_room` | `celly` alanindan ayrildi | `3 + 1` gibi oda bilgisini iki sayisal kolona bolmek icin. |
| `area` | `m²` eki temizlenip sayiya cevrildi | Metrekare alanini sayisal kullanmak icin. |
| `age` | `Sıfır Bina` degeri `0` kabul edildi | Yeni bina bilgisini sayisal yasa cevirmek icin. |
| `floor` | Sayisal katlar dogrudan cevrildi; belirsiz katlar kismen `NaN` birakildi | `Ara Kat` ve `En Üst Kat` gibi ifadelerde kesin kat numarasi yok. |
| `location` | `city`, `district`, `neighborhood` olarak parcandi | Temiz veri sozlesmesi ile uyum saglamak icin. |
| `price_per_m2` | `price / area` ile uretildi | Sozlesmedeki turetilmis kolonu tamamlamak icin. |

## Silinen veya Haric Tutulan Kayitlar

| Kriter | Kayit Sayisi | Gerekce |
| --- | --- | --- |
| `left` = `Kiralık Villa` veya `Kiralık Yazlık` | {stats["non_apartment_rows_dropped"]} | Temiz veri sozlesmesinde mulk tipi kolonu yok; daire disi kayitlar modele karisiklik katmasin diye haric tutuldu. |
| Zorunlu alan parse edilemeyen kayit | {stats["invalid_rows_dropped"]} | Kimlik, fiyat, tarih, oda, alan veya konum gibi cekirdek alanlar bos kalirsa temiz veri sozlesmesi bozulur. |

## Eksik Deger ve Aykiri Deger Ozeti

- `floor` kolonu: {stats["floor_missing_count"]} kayitta sayisal kat net degil oldugu icin `NaN` birakildi.
- `listing_id` tekrar sayisi: {stats["duplicate_listing_id_rows"]}
- `price >= 100000` kayit sayisi: {stats["high_price_rows"]}
- Yuksek fiyatli kayitlar otomatik silinmedi; manuel kontrol gerektiren aykiri deger adayi olarak korundu.

## Donusumler

- Kira: Nokta ayiracli fiyat metni tam sayiya cevrildi.
- Metrekare: `celly 2` alanindan rakamsal `area` elde edildi.
- Oda sayisi: `celly` alanindan `room` ve `living_room` elde edildi.
- Konum: `list-view-location` alani `city / district / neighborhood` olarak ayrildi.
- Diger: `floor` icin `Yüksek Giriş -> 0.5`, `Giriş Katı/Zemin/Bahçe Katı -> 0`, `Ara Kat/En Üst Kat -> NaN` karari uygulandi.

## Sonraki Dogrulama Adimi Icin Notlar

- `floor` icin `NaN` kalan kayitlar ve `Yüksek Giriş` gibi yarim kat kararlari gozden gecirilmeli.
- Cok yuksek fiyatli ilanlar manuel kontrol listesine alinmali.
- `clean_data.csv`, `CLEAN_DATA_CONTRACT.md` zorunlu kolonlariyla uyumludur.
"""


def main() -> None:
    raw_df = pd.read_csv(RAW_PATH, dtype=str)
    clean_df, stats = build_clean_data(raw_df)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(OUTPUT_PATH, index=False)
    REPORT_PATH.write_text(build_report(clean_df, stats), encoding="utf-8")

    print(f"Saved clean data: {OUTPUT_PATH}")
    print(f"Saved report: {REPORT_PATH}")
    print(f"Rows: {stats['clean_rows']}")
    print("Columns:")
    for column in clean_df.columns:
        print(f"- {column}")


if __name__ == "__main__":
    main()
