from pathlib import Path

from dados import criar_dados_empresa_alvo, criar_dados_empresas_analisadas
from analise_dados import analise_indicadores, analise_estatistica
from valores_assumidos import assumir_valores
import pandas as pd

import openpyxl
from openpyxl.cell.cell import Cell
from openpyxl.styles import Alignment, PatternFill,  Font


def exportar_para_excel(nome_da_folha: str, nome_da_tabela: pd.DataFrame, indice= False) -> None:
    """

    """
    pasta= Path(__file__).resolve().parent.parent
    ficheiro_xlsx= pasta/"dados"/"precedent_transactions_analysis.xlsx"
    ficheiro_xlsx.parent.mkdir(parents= True, exist_ok= True)
    nome_da_tabela= nome_da_tabela.round(2)
    startrow= 1
    startcol=1

    if ficheiro_xlsx.exists():
        with pd.ExcelWriter(ficheiro_xlsx, engine= "openpyxl", mode="a", if_sheet_exists= "replace") as writer:
            nome_da_tabela.to_excel(writer, sheet_name= nome_da_folha, index= indice, startrow= startrow, startcol= startcol)
    else:
        with pd.ExcelWriter(ficheiro_xlsx, engine= "openpyxl", mode="w") as writer:
            nome_da_tabela.to_excel(writer, sheet_name= nome_da_folha, index= indice, startrow= startrow, startcol= startcol)



    
    def format_cabecalho (celula: Cell) -> None:
        celula.font= Font(
                name= "Calibri",
                size= 11,
                bold= True,
                color= "FFFFFF"
                )

        celula.fill= PatternFill(
                start_color= "1F4E78",
                end_color= "1F4E78",
                fill_type= "solid"
                )        

        celula.alignment= Alignment(
                horizontal= "right",
                vertical= "center"
                )



    def format_indice(celula: Cell) -> None:
        celula.font= Font(
                name= "Calibri",
                size= 11,
                bold= True,
                color= "FFFFFF"
                )

        celula.fill= PatternFill(
                start_color= "1F4E78",
                end_color= "1F4E78",
                fill_type= "solid"
                )

        celula.alignment= Alignment(
                horizontal= "left",
                vertical= "center"
                )


    def format_corpo(celula: Cell) -> None:
        celula.font= Font(
                name= "Calibri",
                size= 10,
                bold= False,
                color= "000000"
                )

        celula.alignment= Alignment(
                horizontal= "right",
                vertical= "center"
                )

    

    wb= openpyxl.load_workbook(ficheiro_xlsx)
    ws= wb[nome_da_folha]

    startcol+= 1
    startrow+= 1

    maior_comprimento_indice= 0
    maior_comprimento_cabecalho_corpo= 0

    for i in range(startrow, ws.max_row +1):
        for ii in range(startcol, ws.max_column +1):
            celula= ws.cell(row= i, column= ii)
            comprimento_da_celula= len(str(celula.value or ""))

            if ii == startcol:
                format_indice(celula)
                if comprimento_da_celula > maior_comprimento_indice:
                    maior_comprimento_indice= comprimento_da_celula

            elif i == startrow and ii != startcol:
                format_cabecalho(celula)
                if comprimento_da_celula > maior_comprimento_cabecalho_corpo:
                    maior_comprimento_cabecalho_corpo= comprimento_da_celula

            else:
                format_corpo(celula)
                if comprimento_da_celula > maior_comprimento_cabecalho_corpo:
                    maior_comprimento_cabecalho_corpo= comprimento_da_celula



    for ii in range(startcol, ws.max_row +1):
        letra_coluna= openpyxl.utils.get_column_letter(ii)
        if ii == startcol:
            ws.column_dimensions[letra_coluna].width= maior_comprimento_indice +4
        else:
            ws.column_dimensions[letra_coluna].width= maior_comprimento_cabecalho_corpo +4


    wb.save(ficheiro_xlsx)



if __name__ == "__main__":
    dados_das_empresas_analisadas= criar_dados_empresas_analisadas()
    exportar_para_excel("Empresas analizadas", dados_das_empresas_analisadas)

    dados_da_empresa_alvo= criar_dados_empresa_alvo()
    exportar_para_excel("Empresa alvo", dados_da_empresa_alvo)

    indicadores= analise_indicadores(dados_das_empresas_analisadas)
    exportar_para_excel("Indicadores", indicadores)

    estatisticas= analise_estatistica(indicadores)
#   estatisticas= estatisticas.reset_index()
#   estatisticas= estatisticas.rename(columns= {"index": "Critério"})
    exportar_para_excel("Estatística", estatisticas, indice= True)

    valores_assumidos_media= assumir_valores("mean", estatisticas, dados_da_empresa_alvo)
    exportar_para_excel("Valores assumidos média", valores_assumidos_media)

    valores_assumidos_mediana= assumir_valores("50%", estatisticas, dados_da_empresa_alvo)
    exportar_para_excel("Valores assumidos mediana", valores_assumidos_mediana)

