import streamlit as st

st.title("Bloc de Notas 📝")

plantilla = """Nombre:
Rut:
Servicio:

Consulta:
Solución:

Atte Ejecutivo"""

st.download_button(
    "⬇️ Descargar Bloc de Notas",
    data=plantilla,
    file_name="plantilla.txt",
    mime="text/plain"
)
