import pandas as pd


def assumir_valores(criterio: str, estatisticas_das_empresas_analizadas: pd.DataFrame, dados_da_empresa_alvo: pd.DataFrame)-> pd.DataFrame:
    """

    """
    linhas=[
            "EV assumido",
            "Dívida total",
            "Caixa / Banco",
            "Equity value assumido",
            "Número de ações",
            "Preço por ação assumido",
            ]

    colunas= [
            "EV / Vendas",
            "EV / EBITDA"
            ]

    valores_assumidos= pd.DataFrame(index=linhas, columns= colunas)
    dados_da_empresa_alvo= dados_da_empresa_alvo.set_index("Nome da empresa")

    for i in ["Dívida total", "Caixa / Banco", "Número de ações"]:
        valores_assumidos.loc[i]= dados_da_empresa_alvo.loc[i, "MidTech Corp"]
    
    for i in valores_assumidos.columns:
        if i == "EV / Vendas":
            valores_assumidos.loc["EV assumido", i]= estatisticas_das_empresas_analizadas.loc[criterio, i] * dados_da_empresa_alvo.loc["Vendas", "MidTech Corp"]
        if i == "EV / EBITDA":
            valores_assumidos.loc["EV assumido", i]= estatisticas_das_empresas_analizadas.loc[criterio, i] * dados_da_empresa_alvo.loc["Vendas", "MidTech Corp"]



    valores_assumidos.loc["Equity value assumido"]= valores_assumidos.loc["EV assumido"] - valores_assumidos.loc["Dívida total"] + valores_assumidos.loc["Caixa / Banco"]
    valores_assumidos.loc["Preço por ação assumido"]= valores_assumidos.loc["Equity value assumido"] / valores_assumidos.loc["Número de ações"]

    valores_assumidos= valores_assumidos.reset_index()
    valores_assumidos= valores_assumidos.rename(columns= {"index": "Rúbrica"})

    colunas_numericas= ["EV / Vendas", "EV / EBITDA"]
    for col in colunas_numericas:
        valores_assumidos[col] = pd.to_numeric(valores_assumidos[col], errors="coerce")


    return valores_assumidos.round(2)
