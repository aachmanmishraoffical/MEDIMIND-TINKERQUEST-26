import os
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

MODEL_PATH = Path("models/diabetes_rf.pkl")
DATA_PATH = Path("data/diabetes.csv")
DATA_URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
MODEL_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]
FEATURE_NAMES = MODEL_COLUMNS.copy()


def _download_data() -> pd.DataFrame:
    if not DATA_PATH.parent.exists():
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)

    df = pd.read_csv(DATA_URL, header=None)
    df.columns = MODEL_COLUMNS + ["Outcome"]
    df.to_csv(DATA_PATH, index=False)
    return df


def train_model() -> tuple[Pipeline, np.ndarray]:
    df = _download_data()
    x = df[MODEL_COLUMNS]
    y = df["Outcome"]

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("classifier", RandomForestClassifier(n_estimators=120, random_state=42)),
        ]
    )
    pipeline.fit(x_train, y_train)

    y_pred = pipeline.predict(x_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Training complete. Test accuracy: {accuracy:.3f}")

    return pipeline, _get_feature_importance(pipeline)


def _get_feature_importance(model: Pipeline) -> np.ndarray | None:
    if hasattr(model, "named_steps") and "classifier" in model.named_steps:
        classifier = model.named_steps["classifier"]
    else:
        classifier = model

    if hasattr(classifier, "feature_importances_"):
        return classifier.feature_importances_

    return None


def save_model(model: Pipeline) -> None:
    if not MODEL_PATH.parent.exists():
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model, file)


def load_model() -> tuple[Pipeline, np.ndarray | None]:
    if MODEL_PATH.exists():
        with open(MODEL_PATH, "rb") as file:
            model = pickle.load(file)
        return model, _get_feature_importance(model)

    model, importance = train_model()
    save_model(model)
    return model, importance
