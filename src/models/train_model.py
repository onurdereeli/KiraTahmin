from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_PATH = PROJECT_ROOT / "data" / "processed" / "model_data.csv"

TARGET_COLUMN = "price"
BASE_FEATURES = [
    "area",
    "room",
    "living_room",
    "total_rooms",
    "age",
    "floor",
    "is_new_building",
    "district",
]
LEAKAGE_RISK_FEATURE = "price_per_m2"

NUMERIC_FEATURES = [
    "area",
    "room",
    "living_room",
    "total_rooms",
    "age",
    "floor",
    "is_new_building",
    "price_per_m2",
]
CATEGORICAL_FEATURES = ["district"]

RANDOM_STATE = 42
TEST_SIZE = 0.2


def load_model_data(input_path: Path = INPUT_PATH) -> pd.DataFrame:
    if not input_path.exists():
        raise FileNotFoundError(
            f"Model data file not found: {input_path}. "
            "Run src/features/build_features.py after clean_data.csv is ready."
        )

    return pd.read_csv(input_path)


def validate_columns(df: pd.DataFrame, features: list[str]) -> None:
    required_columns = [TARGET_COLUMN, *features]
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError("model_data.csv is missing columns: " + ", ".join(missing_columns))


def make_preprocessor(features: list[str]) -> ColumnTransformer:
    numeric_features = [feature for feature in NUMERIC_FEATURES if feature in features]
    categorical_features = [feature for feature in CATEGORICAL_FEATURES if feature in features]

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_features),
            ("categorical", categorical_pipeline, categorical_features),
        ],
        remainder="drop",
    )


def make_models() -> dict[str, object]:
    return {
        "LinearRegression": LinearRegression(),
        "RandomForestRegressor": RandomForestRegressor(
            n_estimators=300,
            random_state=RANDOM_STATE,
            # Some Windows sandboxed environments block parallel worker setup.
            # Keep the baseline model deterministic and runnable everywhere.
            n_jobs=1,
        ),
    }


def evaluate_predictions(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    mse = mean_squared_error(y_true, y_pred)
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": float(np.sqrt(mse)),
        "R2": r2_score(y_true, y_pred),
    }


def train_and_evaluate(
    df: pd.DataFrame,
    scenario_name: str,
    features: list[str],
) -> tuple[list[dict[str, float | str]], dict[str, object]]:
    validate_columns(df, features)

    X = df[features]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )

    results = []
    fitted_pipelines = {}

    for model_name, model in make_models().items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", make_preprocessor(features)),
                ("model", model),
            ]
        )
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        metrics = evaluate_predictions(y_test, predictions)

        results.append(
            {
                "scenario": scenario_name,
                "model": model_name,
                **metrics,
            }
        )
        fitted_pipelines[f"{scenario_name} | {model_name}"] = pipeline

    return results, fitted_pipelines


def get_feature_names(pipeline: Pipeline) -> list[str]:
    preprocessor = pipeline.named_steps["preprocessor"]
    return preprocessor.get_feature_names_out().tolist()


def print_feature_importance(best_name: str, best_pipeline: Pipeline) -> None:
    model = best_pipeline.named_steps["model"]
    if not hasattr(model, "feature_importances_"):
        print("\nFeature importance: Best model does not provide feature_importances_.")
        return

    feature_names = get_feature_names(best_pipeline)
    importance_df = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": model.feature_importances_,
        }
    ).sort_values("importance", ascending=False)

    print(f"\nFeature importance for {best_name}:")
    print(importance_df.head(20).to_string(index=False))


def main() -> None:
    df = load_model_data()

    scenarios = {
        "Model A - without_price_per_m2": BASE_FEATURES,
        "Model B - with_price_per_m2": [*BASE_FEATURES, LEAKAGE_RISK_FEATURE],
    }

    all_results = []
    all_pipelines = {}

    for scenario_name, features in scenarios.items():
        print(f"\n{scenario_name}")
        print("Target:")
        print(f"- {TARGET_COLUMN}")
        print("Features:")
        for feature in features:
            print(f"- {feature}")

        results, fitted_pipelines = train_and_evaluate(df, scenario_name, features)
        all_results.extend(results)
        all_pipelines.update(fitted_pipelines)

    results_df = pd.DataFrame(all_results).sort_values(
        by=["RMSE", "MAE"],
        ascending=[True, True],
    )

    print("Model comparison:")
    print(results_df.to_string(index=False))

    best_result = results_df.iloc[0]
    best_name = f"{best_result['scenario']} | {best_result['model']}"

    print("\nBest result:")
    print(best_result.to_string())
    print(
        "\nShort comment: lower RMSE and MAE are better, while higher R2 is better. "
        "If Model B wins by a large margin, remember that price_per_m2 is directly "
        "derived from price and may cause target leakage in real predictions."
    )

    print_feature_importance(best_name, all_pipelines[best_name])


if __name__ == "__main__":
    main()
