import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Patient Risk Profiling Dashboard")

df = pd.read_csv("data/patients_sample.csv")
st.subheader("Sample Patient Data")
st.dataframe(df)

fig, ax = plt.subplots(figsize=(6,4))
sns.countplot(x="risk_label", data=df, ax=ax)
plt.title("Risk Distribution")
st.pyplot(fig)
