import streamlit as st

st.title("Plantilla - Atención Cliente 📝")

nombre = st.text_input("Nombre")
rut = st.text_input("Rut")
servicio = st.text_input("Servicio")
consulta = st.text_area("Consulta")
solucion = st.text_area("Solución")
ejecutivo = st.text_input("Nombre Ejecutivo")

if st.button("Crear bloc de notas"):
    texto_final = f"""Nombre: {nombre}
Rut: {rut}
Servicio: {servicio}

Consulta: {consulta}
Solución: {solucion}

Atte {ejecutivo}"""

    st.code(texto_final)

    st.download_button(
        "⬇️ Descargar Bloc de Notas",
        data=texto_final,
        file_name=f"{nombre} - {servicio}.txt",
        mime="text/plain"
    )
