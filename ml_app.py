import streamlit as st
import pandas as pd
import joblib

DEPARTMENTS = ['Sales & Marketing', 'Operations', 'Technology', 'Analytics',
               'R&D', 'Procurement', 'Finance', 'HR', 'Legal']
REGIONS = [f'region_{i}' for i in range(1, 35)]
EDUCATIONS = ["Below Secondary", "Bachelor's", "Master's & above"]
GENDERS = ['Male', 'Female']
RECRUITMENTS = ['Referred', 'Sourcing', 'Others']

DEP_ENC = {v: i + 1 for i, v in enumerate(DEPARTMENTS)}
REG_ENC = {v: i + 1 for i, v in enumerate(REGIONS)}
EDU_ENC = {v: i + 1 for i, v in enumerate(EDUCATIONS)}
GEN_ENC = {'Male': 1, 'Female': 2}
REC_ENC = {'Referred': 1, 'Sourcing': 2, 'Others': 3}


@st.cache_resource
def load_model():
    return joblib.load("model_grad.pkl")


def run_ml_app():
    st.title("Promotion Prediction")
    st.caption("Fill in the employee's details and click Predict.")
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        department = st.selectbox("Department", DEPARTMENTS)
        region = st.selectbox("Region", REGIONS)
        education = st.selectbox("Education Level", EDUCATIONS)
        gender = st.radio("Gender", GENDERS, horizontal=True)
        recruitment = st.selectbox("Recruitment Channel", RECRUITMENTS)
        awards = st.radio("Awards Won", ["No", "Yes"], horizontal=True)

    with col2:
        age = st.slider("Age", 20, 60, 30)
        service = st.slider("Length of Service (years)", 1, 37, 5)
        training = st.slider("No. of Trainings", 1, 10, 2)
        rating = st.slider("Previous Year Rating", 1, 5, 3)
        avg_training = st.slider("Avg Training Score", 0, 100, 60)

    st.divider()

    if st.button("Predict Promotion", type="primary", width='stretch'):
        encoded = [
            DEP_ENC[department],
            REG_ENC[region],
            EDU_ENC[education],
            GEN_ENC[gender],
            REC_ENC[recruitment],
            training,
            age,
            rating,
            service,
            1 if awards == "Yes" else 0,
            avg_training,
        ]

        model = load_model()
        feature_cols = [
            'department', 'region', 'education', 'gender', 'recruitment_channel',
            'no_of_trainings', 'age', 'previous_year_rating', 'length_of_service',
            'awards_won', 'avg_training_score',
        ]
        input_df = pd.DataFrame([encoded], columns=feature_cols)
        prediction = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0]

        promoted_pct = round(proba[1] * 100, 1)
        not_promoted_pct = round(proba[0] * 100, 1)

        st.subheader("Result")
        if prediction == 1:
            st.success("**Promoted** — This employee is likely to receive a promotion.")
        else:
            st.warning("**Not Promoted** — This employee is unlikely to receive a promotion.")

        col_a, col_b = st.columns(2)
        col_a.metric("Promotion Probability", f"{promoted_pct}%")
        col_b.metric("Not Promoted Probability", f"{not_promoted_pct}%")

        st.progress(int(promoted_pct), text=f"Confidence: {promoted_pct}%")
