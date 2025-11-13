import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from fpdf import FPDF

st.set_page_config(page_title="CardiCare Dashboard", layout="wide", page_icon="💓")

# Load dataset
df = pd.read_csv("data/patients_sample.csv")

# Sidebar
st.sidebar.header("🩺 CardiCare - Patient Risk Profiling")
st.sidebar.markdown("Monitor, Analyze, and Predict Patient Health Risks")

# Navigation
page = st.sidebar.radio("Navigate", ["Home", "Analytics", "Predict Risk", "Generate Report"])

# --- HOME ---
if page == "Home":
    st.title("💓 CardiCare - Patient Risk Profiling System")
    st.markdown("### Welcome to your personalized healthcare analytics dashboard.")
    st.markdown("This platform analyzes patient health data and predicts potential cardiovascular risks using machine learning and big data analytics.")
    st.image("https://cdn.pixabay.com/photo/2016/03/31/20/40/stethoscope-1298056_960_720.png", use_column_width=True)
    st.markdown("#### 👇 Use the sidebar to explore analytics, predict new risks, or generate detailed reports.")

# --- ANALYTICS ---
elif page == "Analytics":
    st.header("📊 Patient Data Insights")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Risk Category Distribution")
        fig1 = px.histogram(df, x="risk_label", color="risk_label", title="Patient Risk Distribution")
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("Correlation Heatmap")
        fig2, ax = plt.subplots(figsize=(5,4))
        sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig2)

    st.subheader("Age vs Cholesterol by Risk Level")
    fig3 = px.scatter(df, x="age", y="cholesterol", color="risk_label",
                      title="Age vs Cholesterol (by Risk Category)",
                      size="bp", hover_data=["patient_id"])
    st.plotly_chart(fig3, use_container_width=True)

# --- PREDICT RISK ---
elif page == "Predict Risk":
    st.header("🧮 Predict New Patient Risk")

    age = st.slider("Age", 18, 90, 40)
    bp = st.slider("Blood Pressure", 80, 200, 120)
    cholesterol = st.slider("Cholesterol", 100, 300, 180)
    diabetes = st.selectbox("Diabetes", ["No", "Yes"])
    smoker = st.selectbox("Smoker", ["No", "Yes"])

    if st.button("Predict Risk"):
        risk_score = (bp/200 + cholesterol/300 + (1 if diabetes == "Yes" else 0) + (1 if smoker == "Yes" else 0)) / 3
        if risk_score > 1:
            st.error("⚠️ High Risk: Immediate medical attention recommended!")
        elif risk_score > 0.6:
            st.warning("🟠 Medium Risk: Regular monitoring advised.")
        else:
            st.success("🟢 Low Risk: Healthy range maintained.")

# --- GENERATE REPORT ---
elif page == "Generate Report":
    st.header("🧾 Generate Patient Report")

    selected_id = st.selectbox("Select Patient ID", df["patient_id"])
    patient = df[df["patient_id"] == selected_id].iloc[0]

    st.write("### Patient Summary")
    st.json(patient.to_dict())

    if st.button("Generate PDF Report"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(200, 10, txt="Patient Risk Profile Report", ln=True, align='C')
        pdf.set_font("Arial", size=12)
        for key, value in patient.items():
            pdf.cell(200, 10, txt=f"{key}: {value}", ln=True)
        pdf.output(f"output/patient_{patient['patient_id']}_report.pdf")
        st.success(f"✅ Report generated: output/patient_{patient['patient_id']}_report.pdf")
