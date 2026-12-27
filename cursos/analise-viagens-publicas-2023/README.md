# Análise & ETL de Viagens a Serviço — Portal da Transparência (2023)

Estudo prático de exploração e estruturação de pipeline **ETL (Extract, Transform, Load)** sobre os microdados públicos de viagens a serviço do Governo Federal referentes ao ano de **2023**.

> **Nota de governança de arquivos:** os arquivos CSV brutos da pasta `banco/` somam aproximadamente **1,1 GB** (95 MB a 465 MB por arquivo) e ultrapassam o limite do GitHub (100 MB). Por isso, `cursos/analise-viagens-publicas-2023/banco/*.csv` é mantido exclusivamente em ambiente local e ignorado via `.gitignore`.

---

## Contexto e Objetivo

Bases governamentais abertas chegam fragmentadas em múltiplas tabelas relacionais (viagens, passagens, trechos e pagamentos), com milhões de linhas, colunas com codificação específica, valores ausentes e formatos inconsistentes.

Este projeto exercita o ciclo completo de **engenharia e análise exploratória**:
1. Ingestão e inspeção de múltiplas tabelas relacionadas por identificador de viagem.
2. Tratamento de tipos, datas, valores monetários e inconsistências.
3. Cruzamento analítico e construção de visualizações para entender concentração de gastos, destinos e comportamento das viagens.

---

## Notebooks do Projeto

| Arquivo | Células | Conteúdo & Abordagem | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `1_exploracao_passo_a_passo_viagens_2023.ipynb` | 32 | Carga dos dados, inspeção estrutural, tratamento inicial, cruzamentos e análises visuais sobre o DataFrame | `pandas` `numpy` `matplotlib` `seaborn` `plotly` `sklearn` |
| `2_etl_analise_viagens_publicas_2023.ipynb` | 9 | Consolidação enxuta do fluxo de extração, transformação e geração de visões analíticas do Portal da Transparência | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |

---

## Esquema dos Dados (`banco/`)

Para reproduzir os notebooks localmente:

1. Acesse o [Portal da Transparência — Download de Dados de Viagens](https://portaldatransparencia.gov.br/download-de-dados/viagens).
2. Baixe o pacote referente ao ano **2023**.
3. Extraia os 4 arquivos CSV dentro de `cursos/analise-viagens-publicas-2023/banco/`:
   - `2023_Viagem.csv` (~465 MB) — registro mestre da viagem, órgão, motivo e período.
   - `2023_Passagem.csv` (~95 MB) — detalhes de emissão de bilhetes e tarifas.
   - `2023_Trecho.csv` (~287 MB) — origem, destino, meio de transporte e datas por trecho.
   - `2023_Pagamento.csv` (~251 MB) — valores de diárias, passagens e restituições.

---

## Como Executar

```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn jupyter
jupyter notebook
```
