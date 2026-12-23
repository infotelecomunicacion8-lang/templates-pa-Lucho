import streamlit as st

st.title("Template 2 📝")

plantilla = """Nombre:
Rut:
Servicio del template 2:

Consulta:
Solución:

Atte Ejecutivo"""

st.download_button(
    "⬇️ Descargar Bloc de Notas",
    data=plantilla,
    file_name="plantilla.txt",
    mime="text/plain"
)

st.title("Template 1 📝")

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
