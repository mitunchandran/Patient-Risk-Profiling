import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_predictions(predictions):
    os.makedirs("output", exist_ok=True)
    pdf = predictions.toPandas()

    plt.figure(figsize=(6, 4))
    sns.countplot(x="prediction", data=pdf, palette="coolwarm")
    plt.title("Predicted Risk Distribution")
    plt.xlabel("Predicted Risk Level")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("output/predicted_distribution.png")
    print("📈 Saved chart to output/predicted_distribution.png")
