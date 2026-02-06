import pandas as pd
from datetime import datetime

ARQUIVO_ESTOQUE = "estoque.xlsx"

def criar_estoque():
    dados = [
    {"item": "sanduiche", "quantidade":10, "estoque_minimo":6, "unidade": "un", "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M")},
    {"item": "suco", "quantidade":20, "estoque_minimo":10, "unidade": "un", "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M")},
    {"item": "salada", "quantidade":15, "estoque_minimo":5, "unidade": "un", "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M")},
    {"item": "agua", "quantidade":10, "estoque_minimo":20, "unidade": "un", "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M")},
    {"item": "bolo", "quantidade":8, "estoque_minimo":4, "unidade": "un", "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M")}
]
    df= pd.DataFrame(dados)
    df.to_excel(ARQUIVO_ESTOQUE, index=False)
    return df



def ler_estoque():
    return pd.read_excel(ARQUIVO_ESTOQUE)
