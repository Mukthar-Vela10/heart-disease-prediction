from pathlib import Path
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUM = ["Age", "BP", "Cholesterol", "Max HR", "ST depression", "Number of vessels fluro"]
CAT = ["Chest pain type", "EKG results", "Slope of ST", "Thallium"]


@st.cache_resource
def load_model():
    df = pd.read_csv(Path(__file__).parent / "Heart_Disease_Prediction.csv")
    X = df.drop(columns="Heart Disease")
    y = df["Heart Disease"].map({"Absence": 0, "Presence": 1})
    prep = ColumnTransformer([("num", StandardScaler(), NUM),
                              ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)],
                             remainder="passthrough")
    model = Pipeline([("prep", prep), ("m", LogisticRegression(C=0.1, max_iter=5000))])
    return model.fit(X, y), list(X.columns)


def choose(label, options):
    return st.selectbox(label, list(options), format_func=options.get)


model, columns = load_model()
st.title("Heart Disease Prediction")
st.caption("Student research model trained on 270 records. Not for medical diagnosis.")

yes_no = {0: "No", 1: "Yes"}
with st.form("patient"):
    left, right = st.columns(2)
    with left:
        values = {
            "Age": st.number_input("Age (years)", 29, 77, 54),
            "Sex": choose("Sex", {0: "Female", 1: "Male"}),
            "Chest pain type": choose("Chest pain type", {1: "Typical angina", 2: "Atypical angina",
                                                          3: "Non-anginal pain", 4: "Asymptomatic"}),
            "BP": st.number_input("Resting systolic BP (mmHg)", 94, 200, 130),
            "Cholesterol": st.number_input("Cholesterol (mg/dL)", 126, 564, 245),
            "FBS over 120": choose("Fasting blood sugar over 120 mg/dL", yes_no),
            "EKG results": choose("Resting EKG", {0: "Normal", 1: "ST-T abnormality",
                                                  2: "Left ventricular hypertrophy"}),
        }
    with right:
        values.update({
            "Max HR": st.number_input("Maximum heart rate", 71, 202, 150),
            "Exercise angina": choose("Exercise-induced angina", yes_no),
            "ST depression": st.number_input("ST depression", 0.0, 6.2, 0.8, 0.1),
            "Slope of ST": choose("Slope of ST segment", {1: "Upsloping", 2: "Flat", 3: "Downsloping"}),
            "Number of vessels fluro": st.selectbox("Vessels seen on fluoroscopy", [0, 1, 2, 3]),
            "Thallium": choose("Thallium test", {3: "Normal", 6: "Fixed defect", 7: "Reversible defect"}),
        })
    submitted = st.form_submit_button("Predict")

if submitted:
    p = model.predict_proba(pd.DataFrame([values])[columns])[0, 1]
    st.metric("Estimated probability of heart disease", f"{p:.0%}")
    if p >= 0.5:
        st.error("Model prediction: heart disease present")
    else:
        st.success("Model prediction: heart disease absent")
