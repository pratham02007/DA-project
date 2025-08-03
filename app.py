import streamlit as st
import pandas as pd

st.set_page_config(page_title="Customer Churn Dashborad", layout="wide")
st.title("Introduction to Streamlit")

st.markdown("""
            Use the slider to navigate between:
            - **Analytics Dashborad**
            - **Predict Churn**
            - **Retrain Model**
            """)
