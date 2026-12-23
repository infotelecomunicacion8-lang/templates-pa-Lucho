import streamlit as st

st.title("Bloc de Notas 📝")

texto = st.text_area(
    "Escriba aquí:",
    value="""Nombre:
Rut:
Servicio:

Consulta:
Solución:

Atte Ejecutivo""",
    height=300
)

st.download_button(
    "⬇️ Descargar Bloc de Notas",
    data=texto,
    file_name="nota.txt",
    mime="text/plain"
)
