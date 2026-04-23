from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_PATH = PROJECT_ROOT / "data" / "processed" / "clean_data.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "model_data.csv"

REQUIRED_COLUMNS = [
    "room",
    "living_room",
    "area",
    "age",
    "price_per_m2",
]


def load_clean_data(input_path: Path = INPUT_PATH) -> pd.DataFrame:
    """Load the already-cleaned data contract file."""
    if not input_path.exists():
        raise FileNotFoundError(
            f"Clean data file not found: {input_path}. "
            "Place the cleaned data at data/processed/clean_data.csv first."
        )

    return pd.read_csv(input_path)


def validate_required_columns(df: pd.DataFrame) -> None:
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(
            "Clean data is missing required columns for feature engineering: "
            + ", ".join(missing_columns)
        )


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create model features without changing the clean data contract upstream."""
    validate_required_columns(df)

    model_df = df.copy()

    model_df["total_rooms"] = model_df["room"] + model_df["living_room"]
    model_df["area_per_room"] = model_df["area"] / model_df["total_rooms"]
    model_df["is_new_building"] = np.where(model_df["age"] <= 1, 1, 0)

    model_df = model_df.replace([np.inf, -np.inf], np.nan)

    return model_df


def save_model_data(df: pd.DataFrame, output_path: Path = OUTPUT_PATH) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)


def main() -> None:
    clean_df = load_clean_data()
    model_df = build_features(clean_df)
    save_model_data(model_df)

    print(f"Saved model data: {OUTPUT_PATH}")
    print(f"Shape: {model_df.shape}")
    print("Columns:")
    for column in model_df.columns:
        print(f"- {column}")


if __name__ == "__main__":
    main()
