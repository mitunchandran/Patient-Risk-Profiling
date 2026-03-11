from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import DecisionTreeClassifier
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

def train_and_evaluate(df):

    feature_cols = ["age", "gender", "ap_hi", "ap_lo", "BMI", "cholesterol_level", "glucose_level", "smoke", "alco", "active"]
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
    data = assembler.transform(df).select("features", "label")

    train, test = data.randomSplit([0.8, 0.2], seed=42)
    dt = DecisionTreeClassifier(labelCol="label", featuresCol="features", maxDepth=5)
    model = dt.fit(train)
    predictions = model.transform(test)
    evaluator = MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="accuracy")
    accuracy = evaluator.evaluate(predictions)
    print(f"✅ Model Test Accuracy: {accuracy:.4f}")

    return model, predictions
