from pathlib import Path
import sys

import pandas as pd
from sklearn.pipeline import Pipeline


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODELS_DIR = PROJECT_ROOT / "src" / "models"
sys.path.append(str(MODELS_DIR))

from train_model import (  # noqa: E402
    BASE_FEATURES,
    TARGET_COLUMN,
    make_models,
    make_preprocessor,
    train_and_evaluate,
    validate_columns,
    load_model_data,
)


APP_SCENARIO_NAME = "Model A - without_price_per_m2"


def prompt_non_negative_float(label: str) -> float:
    while True:
        value = input(f"{label}: ").strip().replace(",", ".")

        if not value:
            print("Bu alan bos birakilamaz.")
            continue

        try:
            number = float(value)
        except ValueError:
            print("Lutfen sayisal bir deger girin.")
            continue

        if number < 0:
            print("Lutfen negatif olmayan bir deger girin.")
            continue

        return number


def prompt_positive_float(label: str) -> float:
    while True:
        number = prompt_non_negative_float(label)
        if number == 0:
            print("Bu alan 0 olamaz.")
            continue
        return number


def prompt_text(label: str) -> str:
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print("Bu alan bos birakilamaz.")


def get_available_districts(df: pd.DataFrame) -> list[str]:
    return sorted(df["district"].dropna().astype(str).str.strip().unique().tolist())


def print_usage_note(df: pd.DataFrame) -> None:
    districts = ", ".join(get_available_districts(df))
    print("\nKira tahmin uygulamasi")
    print("Bu uygulama yalnizca temiz veri ve Model A ile calisir.")
    print("Not: price_per_m2 kullanilmaz; boylece veri sizintisi azaltilir.")
    print(f"Veride bulunan ilce secenekleri: {districts}")


def collect_user_input() -> pd.DataFrame:
    print("\nKira tahmini icin bilgileri girin.")
    print("Not: Uygulama veri sizintisi olusturmamak icin price_per_m2 kullanmaz.")

    area = prompt_positive_float("Metrekare (area)")
    room = prompt_non_negative_float("Oda sayisi (room)")
    living_room = prompt_non_negative_float("Salon sayisi (living_room)")
    age = prompt_non_negative_float("Bina yasi (age)")
    floor = prompt_non_negative_float("Kat (floor)")
    district = prompt_text("Ilce (district)")

    total_rooms = room + living_room
    if total_rooms <= 0:
        print("Oda sayisi ve salon sayisi toplami 0 olamaz. Lutfen tekrar girin.")
        return collect_user_input()

    is_new_building = 1 if age <= 1 else 0

    return pd.DataFrame(
        [
            {
                "area": area,
                "room": room,
                "living_room": living_room,
                "total_rooms": total_rooms,
                "age": age,
                "floor": floor,
                "is_new_building": is_new_building,
                "district": district,
            }
        ],
        columns=BASE_FEATURES,
    )


def choose_model_for_app(df: pd.DataFrame) -> str:
    results, _ = train_and_evaluate(
        df=df,
        scenario_name=APP_SCENARIO_NAME,
        features=BASE_FEATURES,
    )
    results_df = pd.DataFrame(results).sort_values(
        by=["RMSE", "MAE"],
        ascending=[True, True],
    )

    print("\nUygulama modeli karsilastirmasi")
    print("(Sadece Model A kullanilir; price_per_m2 dahil edilmez.)")
    print(results_df.to_string(index=False))

    best_model_name = str(results_df.iloc[0]["model"])
    print(f"\nSecilen uygulama modeli: {best_model_name}")
    return best_model_name


def train_final_model(df: pd.DataFrame, model_name: str) -> Pipeline:
    validate_columns(df, BASE_FEATURES)

    X = df[BASE_FEATURES]
    y = df[TARGET_COLUMN]
    model = make_models()[model_name]

    pipeline = Pipeline(
        steps=[
            ("preprocessor", make_preprocessor(BASE_FEATURES)),
            ("model", model),
        ]
    )
    pipeline.fit(X, y)
    return pipeline


def format_currency(value: float) -> str:
    return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main() -> None:
    df = load_model_data()
    print_usage_note(df)
    model_name = choose_model_for_app(df)
    model = train_final_model(df, model_name)

    user_input = collect_user_input()
    prediction = model.predict(user_input)[0]

    print("\nTahmin sonucu")
    print(f"Tahmini aylik kira: {format_currency(prediction)} TL")
    print(
        "Bu tahmin, temiz veri sonrasi uretilen model verisiyle egitilen "
        "ve price_per_m2 kullanmayan Model A yaklasimi ile uretilmistir."
    )


if __name__ == "__main__":
    main()
