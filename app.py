import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Cyber Risk Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Cyber Risk Dashboard")

df = pd.read_csv("incidentes.csv")

# KPIs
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

st.divider()

# Gráficos
graf1, graf2 = st.columns(2)

with graf1:
    fig = px.pie(
        df,
        names="Severidade",
        title="Incidentes por Severidade",
        color="Severidade",
        color_discrete_map={
            "Alta": "red",
            "Média": "orange",
            "Baixa": "green"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with graf2:
    fig2 = px.bar(
        df,
        x="Incidente",
        color="Status",
        title="Incidentes por Status"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("Tabela de Incidentes")

st.dataframe(
    df,
    use_container_width=True
)
