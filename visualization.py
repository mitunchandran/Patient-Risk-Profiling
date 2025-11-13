import matplotlib.pyplot as plt
import seaborn as sns

def plot_predictions(predictions):
    pdf = predictions.select('prediction', 'label').toPandas()
    pdf['prediction'] = pdf['prediction'].astype(int)
    pdf['label'] = pdf['label'].astype(int)
    plt.figure(figsize=(6,4))
    sns.countplot(x='prediction', data=pdf)
    plt.title('Predicted Risk Categories')
    plt.xlabel('Predicted Label')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('output/prediction_counts.png')
    print('Saved plot to output/prediction_counts.png')
