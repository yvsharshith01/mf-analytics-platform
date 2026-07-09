import streamlit as st
import pandas as pd
import sqlite3
import os

st.set_page_config(page_title="Bluestock MF App", layout="wide")
st.title(" Bluestock Mutual Fund Analytics Portal")
st.markdown("---")

c1, c2, c3 = st.columns(3)
c1.metric("Total Industry AUM", "₹81L Cr", "+14% YoY")
c2.metric("Total Active Folios", "26.12 Cr", "Up from 13.26 Cr")
c3.metric("Flagged Client Churn Risk", "1,332 Accounts", "Interval > 35 Days")

st.subheader(" Simple Risk Recommender Module")
risk_profile = st.selectbox("Identify Your Risk Appetite Profile:", ["Low", "Moderate", "High"])

# Direct placeholder to showcase functional UI
st.info(f"Showing recommendations targeting standard deviation levels fit for a {risk_profile} risk tier profile.")
demo_data = {
    'scheme_name': ['Kotak Emerging Equity', 'ICICI Pru Midcap', 'Nippon Large Cap'],
    'risk_grade': ['High', 'High', 'Moderate'],
    'sharpe_ratio': [0.96, 0.95, 0.82]
}
df = pd.DataFrame(demo_data)
st.dataframe(df)