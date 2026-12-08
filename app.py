import csv
import io

import streamlit as st

from indices_climaticos import CAMPOS_OBRIGATORIOS, calcular_indices


st.set_page_config(page_title="Calculadora de índices climáticos", page_icon="🌦️")
st.title("Calculadora de índices climáticos")
st.write(
    "Envie um arquivo CSV com observações diárias para calcular índices de "
    "precipitação e temperatura."
)
st.caption(
    "O CSV deve conter as colunas data, precipitacao_mm, tmin_c e tmax_c. "
    "Use datas no formato AAAA-MM-DD."
)

arquivo = st.file_uploader("Selecione um arquivo CSV", type="csv")

if arquivo is not None:
    try:
        texto = arquivo.getvalue().decode("utf-8-sig")
        leitor = csv.DictReader(io.StringIO(texto))
        campos = leitor.fieldnames or []
        ausentes = [campo for campo in CAMPOS_OBRIGATORIOS if campo not in campos]
        if ausentes:
            raise ValueError(f"Colunas obrigatórias ausentes: {', '.join(ausentes)}.")

        resultados = calcular_indices(leitor)
    except (UnicodeDecodeError, csv.Error, ValueError) as erro:
        st.error(str(erro))
    else:
        st.subheader("Resultados")
        colunas = st.columns(2)
        for indice, (nome, valor) in enumerate(resultados.items()):
            colunas[indice % 2].metric(nome, f"{valor:.2f}" if isinstance(valor, float) else valor)
