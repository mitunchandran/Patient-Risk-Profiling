from pyspark.sql import SparkSession
from preprocessing import preprocess
from feature_extraction import extract_features
from ml_risk_model import train_and_evaluate
from visualization import plot_prediction

DATA_PATH = os.path.join('data', 'big_patient_data.csv')

def run_pipeline():
    spark = SparkSession.builder \
        .appName("CardiCare AI Pipeline") \
        .config("spark.master", "local[*]") \
        .getOrCreate()

    # Load CSV
    df = spark.read.csv(DATA_PATH, header=True, inferSchema=True)
    df.printSchema()

    # Preprocess + Feature Engineering
    df_clean = preprocess(df)
    df_features = extract_features(df_clean)

    # Train Model + Predict
    model, predictions = train_and_evaluate(df_features)

    # Visualize
    plot_predictions(predictions)

    # Convert predictions to Pandas for dashboard use
    pdf = predictions.toPandas()

    spark.stop()
    return pdf

if __name__ == "__main__":
    run_pipeline()
