import streamlit as st

st.title("Templates 📝")

plantilla = """Nombre:
Rut:
Servicio del template 2:

Consulta:
Solución:

Atte Ejecutivo"""

st.download_button(
    "⬇️ Descargar Bloc de Notas",
    data=plantilla,
    file_name="template1.txt",
    mime="text/plain"
)



plantilla = """Nombre:
Rut:
Servicio:

Consulta:
Solución:

Atte Ejecutivo"""

st.download_button(
    "⬇️ Descargar Bloc de Notas",
    data=plantilla,
    file_name="template2.txt",
    mime="text/plain"
)
