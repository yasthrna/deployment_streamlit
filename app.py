import streamlit as st
from ml_app import run_ml_app
from profile_app import run_profile_app

st.set_page_config(
    page_title="Employee Promotion Predictor",
    page_icon="🏆",
    layout="centered",
)

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Prediction", "Employee Profiles"])

if page == "Home":
    st.title("Employee Promotion Predictor")
    st.caption("A machine learning tool for the HR team")
    st.divider()

    st.markdown(
        """
        This app helps HR teams predict whether an employee is likely to receive
        a promotion based on their profile and performance data.
        """
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Departments", "9")
    col2.metric("Regions", "34")
    col3.metric("Model", "Grad. Boosting")

    st.divider()
    st.subheader("How to use")
    st.markdown(
        """
        1. Go to the **Prediction** page from the sidebar.
        2. Fill in the employee's information.
        3. Click **Predict** to see the result.
        """
    )

    with st.expander("Feature Reference"):
        st.markdown(
            """
            | Feature | Values |
            |---|---|
            | Department | Sales & Marketing, Operations, Technology, Analytics, R&D, Procurement, Finance, HR, Legal |
            | Region | Region 1 – Region 34 |
            | Education | Below Secondary, Bachelor's, Master's & above |
            | Gender | Male, Female |
            | Recruitment Channel | Referred, Sourcing, Others |
            | No. of Trainings | 1 – 10 |
            | Age | 20 – 60 |
            | Previous Year Rating | 1 – 5 |
            | Length of Service | 1 – 37 years |
            | Awards Won | Yes / No |
            | Avg Training Score | 0 – 100 |
            """
        )

    st.divider()
    st.caption("Data source: Digital Skola – Human Capital dataset")

elif page == "Employee Profiles":
    run_profile_app()
elif page == "Prediction":
    run_ml_app()
