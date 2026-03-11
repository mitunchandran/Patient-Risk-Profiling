from pyspark.sql import functions as F

def extract_features(df):
    # Create BMI feature
    df = df.withColumn("BMI", F.col("weight") / ((F.col("height") / 100) ** 2))

    # Cholesterol and Glucose category encoding
    df = df.withColumn("cholesterol_level", F.when(F.col("cholesterol") == 1, 0)
                                          .when(F.col("cholesterol") == 2, 1)
                                          .otherwise(2))

    df = df.withColumn("glucose_level", F.when(F.col("gluc") == 1, 0)
                                         .when(F.col("gluc") == 2, 1)
                                         .otherwise(2))

    # Label column (target variable)
    df = df.withColumnRenamed("cardio", "label")
    return df
