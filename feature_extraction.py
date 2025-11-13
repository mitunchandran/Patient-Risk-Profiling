from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml import Pipeline

def extract_features(df):
    indexer = StringIndexer(inputCol='risk_label', outputCol='label')
    assembler = VectorAssembler(inputCols=['age','bp','cholesterol','diabetes','smoker'], outputCol='features')
    pipeline = Pipeline(stages=[indexer, assembler])
    model = pipeline.fit(df)
    out = model.transform(df)
    return out.select('patient_id','features','label')
