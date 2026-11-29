import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cyber Risk Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Cyber Risk Dashboard")

df = pd.read_csv("incidentes.csv")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Incidentes", len(df))

with col2:
    st.metric(
        "Críticos",
        len(df[df["Severidade"] == "Alta"])
    )

with col3:
    st.metric(
        "Fechados",
        len(df[df["Status"] == "Fechado"])
    )

st.subheader("Dados dos Incidentes")

st.dataframe(df)
