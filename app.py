import streamlit as st
import pandas as pd

from extractor.pdf_reader import extraer_datos_pdf
from utils.validador import validar_datos
from generadores.informe import generar_informe
from generadores.resolucion_word import generar_resolucion_word

st.title("Contralor Digital PRO")

pdf = st.file_uploader("Expediente PDF", type="pdf")
excel_horas = st.file_uploader("Excel Horas", type="xlsx")
excel_dsf = st.file_uploader("Excel DSF", type="xlsx")

if st.button("Analizar"):

    data_pdf = extraer_datos_pdf(pdf)

    df_horas = pd.read_excel(excel_horas)
    df_dsf = pd.read_excel(excel_dsf)

    resultado = validar_datos(data_pdf, df_horas, df_dsf)

    st.write(resultado)

    informe = generar_informe(resultado)

    with open("informe.txt", "w") as f:
        f.write(informe)

    generar_resolucion_word(resultado, "resolucion.docx")

    st.download_button("Descargar Informe", informe, "informe.txt")

    with open("resolucion.docx", "rb") as f:
        st.download_button("Descargar Resolución", f, "resolucion.docx")
