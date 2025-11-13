from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

def train_and_evaluate(df):
    train, test = df.randomSplit([0.8, 0.2], seed=42)
    rf = RandomForestClassifier(labelCol='label', featuresCol='features', numTrees=20)
    model = rf.fit(train)
    predictions = model.transform(test)
    evaluator = MulticlassClassificationEvaluator(labelCol='label', predictionCol='prediction', metricName='accuracy')
    acc = evaluator.evaluate(predictions)
    print(f'Test Accuracy: {acc:.4f}')
    return model, predictions
