from pyspark.sql import functions as F

def preprocess(df):

    df = df.dropna()

  
    df = df.dropDuplicates()
    if "age" in df.columns and df.select("age").first().age > 100:
        df = df.withColumn("age", (F.col("age") / 365).cast("int"))
    if "gender" in df.columns:
        df = df.withColumn("gender", F.when(F.col("gender") == 2, 0).otherwise(F.col("gender")))

    return df
