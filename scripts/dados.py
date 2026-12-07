import pandas as pd


def criar_dados_empresa_alvo()-> pd.DataFrame:
    """

    """
    dados_da_empresa_alvo= pd.DataFrame()
    dados_da_empresa_alvo["Nome da empresa"]= [
            "Rúbricas",
            "Vendas",
            "EBITDA",
            "Dívida total",
            "Caixa / Banco",
            "Número de ações",
            "Preço por ação",
            ]

    dados_da_empresa_alvo["MidTech Corp"]= [
            "Valores",
            900000000,
            180000000,
            150000000,
            100000000,
            80000000,
            22,
            ]

    return dados_da_empresa_alvo


def criar_dados_empresas_analisadas()-> pd.DataFrame:
    """

    """
    dados_das_empresas_analisadas=pd.DataFrame()
    dados_das_empresas_analisadas["Adquirentes"]=[
            "BigTech",
            "CloudCorp",
            "PEFund",
            "StrategicCo",
            "TechGiant",
            ]

    dados_das_empresas_analisadas["Adquiridas"]=[
            "AppCo",
            "SaaSTech",
            "DataPlatform",
            "SoftModule",
            "AnalyticsPro",
            ]

    dados_das_empresas_analisadas["Preço de venda (=EV)"]=[
            2500000000,
            1800000000,
            1200000000,
            3000000000,
            2200000000,
            ]

    dados_das_empresas_analisadas["Vendas"]=[
            500000000,
            400000000,
            280000000,
            600000000,
            440000000,
            ]

    dados_das_empresas_analisadas["EBITDA"]=[
            100000000,
            150000000,
            110000000,
            200000000,
            180000000,
            ]

    return dados_das_empresas_analisadas

