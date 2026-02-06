from model import estoque
import pandas as pd

def verificar_estoque():
    df = estoque.ler_estoque()
    alertas = df[df['quantidade'] < df['estoque_minimo']]
    return alertas

def gerar_mensagem(alertas):
    if alertas.empty:
        return "Todos os itens estão com estoque suficiente."
    
    mensagem = "⚠️ Itens abaixo do estoque mínimo:\n\n"

    for _, row in alertas.iterrows():
        mensagem += f"- {row['item']}: {row['quantidade']} {row['unidade']} (Mínimo: {row['estoque_minimo']} {row['unidade']})\n"
    return mensagem
