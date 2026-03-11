# create_sklearn_serving.py
import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/big_patient_data.csv")

# assume label column is 'label' (0/1)
X = df[["age","bp","cholesterol","sugar","heartrate","smoking","BMI","bp_status","cholesterol_level"]]
y = df["label"]

sc = StandardScaler()
Xs = sc.fit_transform(X)

Xtr, Xte, ytr, yte = train_test_split(Xs,y,test_size=0.2, random_state=42)
clf = RandomForestClassifier(n_estimators=200)
clf.fit(Xtr,ytr)

print("Sklearn serving accuracy:", clf.score(Xte,yte))
pickle.dump(clf, open("models/sklearn_rf.pkl","wb"))
pickle.dump(sc, open("models/sk_scaler.pkl","wb"))
