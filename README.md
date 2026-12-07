# Precedent Transactions Analysis

Script em Python que faz uma avaliação por múltiplos de transações precedentes (precedent transactions analysis). Carrega dados financeiros de transações históricas de M&A (fusões e aquisições), calcula os seus múltiplos e aplica as estatísticas desses múltiplos (média e mediana) aos dados de uma empresa alvo (MidTech Corp), para estimar o seu enterprise value, equity value e preço por ação. Os resultados são exportados para um ficheiro Excel formatado.

## O que faz

1. Define os dados financeiros da empresa alvo (vendas, EBITDA, dívida total, caixa/banco, número de ações e preço por ação atual) e os dados das transações precedentes (adquirentes, adquiridas, preço de venda / EV, vendas e EBITDA).
2. Calcula os múltiplos de cada transação precedente:
   - EV / Vendas
   - EV / EBITDA
3. Calcula as estatísticas descritivas dos múltiplos (contagem, média, desvio padrão, mínimo, quartis e máximo).
4. Aplica a média e a mediana dos múltiplos à empresa alvo e obtém os valores assumidos:
   - EV assumido = múltiplo × métrica da empresa alvo
   - Equity value assumido = EV assumido − Dívida total + Caixa / Banco
   - Preço por ação assumido = Equity value assumido / Número de ações
5. Exporta todas as tabelas para `dados/precedent_transactions_analysis.xlsx`, uma folha por tabela, com formatação aplicada via `openpyxl`.

Os dados das transações e da empresa alvo estão definidos em `scripts/dados.py` e podem ser alterados.

## Estrutura do projeto

dados/
  precedent_transactions_analysis.xlsx   # gerado pelo script

scripts/
  main.py                                # ponto de entrada e exportação formatada para Excel
  dados.py                               # dados da empresa alvo e das transações precedentes
  analise_dados.py                       # cálculo dos múltiplos e estatísticas descritivas
  valores_assumidos.py                   # valorização da empresa alvo (média e mediana)

## Como executar

python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install pandas openpyxl
python scripts/main.py

**Nota:** Correr sempre a partir da raiz do projeto. O ficheiro Excel é criado automaticamente na pasta `dados/`.

## Folhas do Excel gerado

| Folha | Conteúdo |
| :--- | :--- |
| **Empresas analizadas** | Dados das transações precedentes (adquirentes, adquiridas, EV, vendas e EBITDA) |
| **Empresa alvo** | Inputs financeiros da empresa a avaliar |
| **Indicadores** | Múltiplos (EV / Vendas e EV / EBITDA) de cada transação |
| **Estatística** | Estatísticas descritivas dos múltiplos |
| **Valores assumidos média** | Valorização da empresa alvo usando a média |
| **Valores assumidos mediana** | Valorização da empresa alvo usando a mediana |
```[cite: 6, 7, 8, 9]
