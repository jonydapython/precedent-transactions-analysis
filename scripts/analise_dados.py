import pandas as pd

def analise_indicadores(dados_das_empresas_analisadas: pd.DataFrame)-> pd.DataFrame:
    """

    """
    indicadores_das_empresas_analisadas=pd.DataFrame()

    indicadores_das_empresas_analisadas["Nome da empresa"]=dados_das_empresas_analisadas["Adquiridas"]
    indicadores_das_empresas_analisadas["EV / Vendas"]= dados_das_empresas_analisadas["Preço de venda (=EV)"] / dados_das_empresas_analisadas["Vendas"]
    indicadores_das_empresas_analisadas["EV / EBITDA"]= dados_das_empresas_analisadas["Preço de venda (=EV)"] / dados_das_empresas_analisadas["EBITDA"]
    return indicadores_das_empresas_analisadas


def analise_estatistica(indicadores_das_empresas_analisadas: pd.DataFrame)-> pd.DataFrame:
    """

    """
    estatisticas_das_empresas_analisadas= indicadores_das_empresas_analisadas.describe()

    return estatisticas_das_empresas_analisadas
