import pandas as pd
import os
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

DATA_FILE = "data/big_patient_data.csv"
CHART_PATH = "output/risk_distribution.png"

def run_pipeline(data_file_path=DATA_FILE):

    # ---------- File checks ----------
    if not os.path.exists(data_file_path):
        raise FileNotFoundError(f"Dataset not found at {data_file_path}")

    os.makedirs("output", exist_ok=True)

    # ---------- Load data ----------
    df = pd.read_csv(data_file_path)
    print("✅ Dataset loaded successfully")
    print(df.head())

    # ---------- Required columns ----------
    required_cols = ["risk_label", "age", "bp", "sugar", "cholesterol", "heartrate"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"❌ Missing column: {col}")

    # ---------- Label encoding ----------
    if df["risk_label"].dtype == object:
        df["label"] = df["risk_label"].map({
            "Low Risk": 0,
            "High Risk": 1
        })
    else:
        df["label"] = df["risk_label"]

    df = df.dropna(subset=["label"])

    # ---------- Feature selection ----------
    feature_cols = ["age", "bp", "sugar", "cholesterol", "heartrate"]

    # ---------- Handle missing values ----------
    df[feature_cols] = df[feature_cols].fillna(df[feature_cols].mean())

    X = df[feature_cols]
    y = df["label"]

    # ---------- Train-test split ----------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # ---------- Model training ----------
    model = RandomForestClassifier(
        n_estimators=40,
        random_state=42
    )
    model.fit(X_train, y_train)

    # ---------- Prediction ----------
    y_pred = model.predict(X_test)

    # ---------- Evaluation ----------
    accuracy = accuracy_score(y_test, y_pred)
    print(f"✅ Model Accuracy: {accuracy:.4f}")

    # ---------- Store predictions ----------
    df["prediction"] = model.predict(X)

    # ---------- Visualization (FIXED) ----------
    risk_counts = df["prediction"].map({
        0: "Low Risk",
        1: "High Risk"
    }).value_counts()

    plt.figure(figsize=(6, 4))
    risk_counts.plot(kind="bar")
    plt.title("Patient Risk Distribution")
    plt.xlabel("Risk Category")
    plt.ylabel("Number of Patients")
    plt.tight_layout()
    plt.savefig(CHART_PATH)
    plt.close()

    print(f"✅ Risk distribution chart saved at: {CHART_PATH}")

    return df


# ---------- Run ----------
if __name__ == "__main__":
    run_pipeline()
