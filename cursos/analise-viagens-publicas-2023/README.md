# Análise & ETL de Viagens a Serviço — Portal da Transparência (2023)

Estudo prático de exploração e estruturação de pipeline **ETL (Extract, Transform, Load)** sobre os microdados públicos de viagens a serviço do Governo Federal referentes ao ano-base de **2023**.

> **Nota de governança de arquivos:** os arquivos CSV brutos da pasta `banco/` somam aproximadamente **1,1 GB** (95 MB a 465 MB por arquivo) e ultrapassam o limite de arquivo individual do GitHub (100 MB). Por isso, `cursos/analise-viagens-publicas-2023/banco/*.csv` é mantido exclusivamente em ambiente local e ignorado via `.gitignore`.

---

## Visão Geral & Contexto do Problema

Bases governamentais abertas representam um excelente campo de treino para Engenharia e Análise de Dados porque chegam sem curadoria de Data Warehouse: arquivos pesados, múltiplas tabelas relacionais fragmentadas (viagens, passagens, trechos e pagamentos), codificações específicas (`Windows-1252` / `Latin-1`), separadores `;`, campos monetários em formato brasileiro e valores ausentes.

Este projeto exercita o ciclo completo de **extração, limpeza, cruzamento relacional e visualização analítica**, transformando arquivos brutos dispersos em respostas claras sobre concentração de gastos, órgãos solicitantes e padrões de deslocamento.

---

## Arquitetura dos Dados & Fluxo Analítico

Os microdados do Portal da Transparência dividem cada viagem em quatro entidades complementares:

```mermaid
flowchart LR
    V["2023_Viagem.csv<br/>~465 MB - Registro mestre"] --> J["Cruzamento & ETL<br/>Pandas / NumPy"]
    P["2023_Passagem.csv<br/>~95 MB - Bilhetes e tarifas"] --> J
    T["2023_Trecho.csv<br/>~287 MB - Origem, destino e meio"] --> J
    G["2023_Pagamento.csv<br/>~251 MB - Diárias e valores"] --> J
    J --> A["Análise Exploratória & Visualizações<br/>Matplotlib, Seaborn e Plotly"]
```

---

## Notebooks do Projeto

| Arquivo | Células | Conteúdo & Abordagem Técnica | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `1_exploracao_passo_a_passo_viagens_2023.ipynb` | 32 | Carga dos dados brutos, diagnóstico de schema e tipos, tratamento de strings/datas/valores, cruzamento entre tabelas e construção de análises visuais sobre o DataFrame | `pandas` `numpy` `matplotlib` `seaborn` `plotly` `sklearn` |
| `2_etl_analise_viagens_publicas_2023.ipynb` | 9 | Consolidação enxuta e estruturada do fluxo de extração, transformação e geração de visões analíticas do Portal da Transparência | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |

---

## Perguntas Analíticas Trabalhadas

- Quais órgãos e unidades demandam maior volume de viagens e concentram o maior montante de despesas?
- Como os custos se distribuem entre **diárias**, **passagens** e **outros gastos**?
- Quais trechos, origens/destinos e períodos apresentam maior frequência de deslocamentos?
- Quais inconsistências de dados (nulos, valores zerados ou formatação) exigem tratamento antes da agregação?

---

## Como Obter os Dados e Executar Localmente

1. Acesse o [Portal da Transparência — Download de Dados de Viagens](https://portaldatransparencia.gov.br/download-de-dados/viagens).
2. Baixe o pacote referente ao ano **2023**.
3. Extraia os 4 arquivos CSV dentro de `cursos/analise-viagens-publicas-2023/banco/`:
   - `2023_Viagem.csv`
   - `2023_Passagem.csv`
   - `2023_Trecho.csv`
   - `2023_Pagamento.csv`
4. Instale as dependências e inicie o Jupyter:

```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn jupyter
jupyter notebook
```
