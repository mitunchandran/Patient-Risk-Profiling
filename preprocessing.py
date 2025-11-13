from pyspark.sql.functions import col

def preprocess(df):
    df2 = df.fillna({'age': 0, 'bp': 0, 'cholesterol': 0, 'diabetes': 0, 'smoker': 0})
    for c in ['age', 'bp', 'cholesterol', 'diabetes', 'smoker']:
        df2 = df2.withColumn(c, col(c).cast('double'))
    return df2
