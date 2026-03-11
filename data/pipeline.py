# ================================
# pipeline.py
# Pandas + Scikit-learn ONLY
# ================================

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# --------------------------------
# 1. LOAD DATA FROM CSV
# --------------------------------
def load_data():
    df = pd.read_csv("big_patient_data.csv")
    return df


# --------------------------------
# 2. FEATURE ENGINEERING (PANDAS)
# --------------------------------
def feature_engineering(df):
    # Avoid division by zero
    df["bp_sugar_ratio"] = df["bp"] / (df["sugar"] + 1)
    df["cholesterol_bmi"] = df["cholesterol"] / df["bmi"]
    return df


# --------------------------------
# 3. PREPARE FEATURES & LABEL
# --------------------------------
def prepare_data(df):
    X = df.drop("risk_label", axis=1)
    y = df["risk_label"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler, X.columns


# --------------------------------
# 4. TRAIN MODEL
# --------------------------------
def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print("✅ Model Accuracy:", accuracy)
    return model


# --------------------------------
# 5. SAVE MODEL & SCALER
# --------------------------------
def save_artifacts(model, scaler, columns):
    joblib.dump(model, "risk_model.pkl")
    joblib.dump(scaler, "scaler.pkl")
    joblib.dump(columns, "columns.pkl")
    print("✅ Model artifacts saved")


# --------------------------------
# 6. RUN PIPELINE
# --------------------------------
def run_pipeline():
    print("🚀 Running pipeline...")

    df = load_data()

    # Sanity check
    print("DataFrame type:", type(df))

    df = feature_engineering(df)
    X, y, scaler, columns = prepare_data(df)
    model = train_model(X, y)
    save_artifacts(model, scaler, columns)

    print("🎯 Pipeline executed successfully")


# --------------------------------
# 7. MAIN
# --------------------------------
if __name__ == "__main__":
    run_pipeline()
