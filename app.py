import streamlit as st
import pandas as pd
import re
import logging
import os
from datetime import datetime

# -------------------------
# CONFIGURAÇÃO DE PASTAS E LOG
# -------------------------
for pasta in ["logs", "relatorios"]:
    if not os.path.exists(pasta):
        os.makedirs(pasta)

logging.basicConfig(
    filename='logs/execucao.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# -------------------------
# FUNÇÕES
# -------------------------
def email_valido(email):
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(padrao, str(email))

def processar_pedidos():
    aprovados = 0
    erros = 0

    df = pd.read_excel('dados/pedidos.xlsx')

    for index, row in df.iterrows():
        try:
            if email_valido(row['Email']) and row['Valor'] > 0:
                df.at[index, 'Status'] = 'Aprovado'
                aprovados += 1
                logging.info(f"Linha {index} aprovada.")
            else:
                df.at[index, 'Status'] = 'Erro - Dados inválidos'
                erros += 1
                logging.warning(f"Linha {index} com dados inválidos.")
        except Exception as e:
            df.at[index, 'Status'] = 'Erro no processamento'
            erros += 1
            logging.error(f"Erro na linha {index}: {e}")

    df.to_excel('dados/pedidos_atualizados.xlsx', index=False)
    return aprovados, erros

def gerar_relatorio(aprovados, erros):
    total = aprovados + erros
    data_execucao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    conteudo = f"""
RELATÓRIO DE EXECUÇÃO - RPA PEDIDOS
------------------------------------
Data: {data_execucao}

Total processado: {total}
Aprovados: {aprovados}
Erros: {erros}
Taxa de sucesso: {round((aprovados/total)*100, 2) if total > 0 else 0}%
"""

    nome_arquivo = f"relatorios/relatorio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write(conteudo)

    logging.info("Relatório gerado com sucesso.")

# -------------------------
# INTERFACE STREAMLIT
# -------------------------
st.title("🤖 RPA - Automação de Pedidos")

st.write("Clique no botão para processar a planilha de pedidos automaticamente.")

if st.button("▶️ Processar Pedidos"):
    try:
        aprovados, erros = processar_pedidos()
        gerar_relatorio(aprovados, erros)

        st.success("✅ Automação finalizada com sucesso!")
        st.write(f"Aprovados: {aprovados}")
        st.write(f"Erros: {erros}")
        st.write("Arquivo atualizado salvo em `dados/pedidos_atualizados.xlsx`")
        st.write("Relatório salvo na pasta `relatorios`")
    except Exception as e:
        st.error(f"❌ Erro durante execução: {e}")
