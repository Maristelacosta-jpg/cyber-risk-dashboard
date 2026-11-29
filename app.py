import streamlit as st

st.set_page_config(page_title="Cyber Risk Dashboard")

st.title("🛡️ Cyber Risk Dashboard")

st.metric("Incidentes", 156)
st.metric("Críticos", 23)
st.metric("Vulnerabilidades", 41)

st.write("Dashboard de monitoramento de riscos cibernéticos.")
