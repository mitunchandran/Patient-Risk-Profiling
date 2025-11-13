from pyspark.sql import SparkSession
from preprocessing import preprocess
from feature_extraction import extract_features
from ml_risk_model import train_and_evaluate
from visualization import plot_predictions
import os

DATA_PATH = os.path.join('data', 'patients_sample.csv')

def main():
    spark = SparkSession.builder.appName('Patient Risk Profiling').config('spark.master', 'local[*]').getOrCreate()
    df = spark.read.csv(DATA_PATH, header=True, inferSchema=True)
    df_clean = preprocess(df)
    df_features = extract_features(df_clean)
    model, predictions = train_and_evaluate(df_features)
    plot_predictions(predictions)
    spark.stop()

if __name__ == '__main__':
    main()
