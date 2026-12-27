# Análise de Viagens Públicas (2023)

Exploração passo a passo e pipeline ETL sobre os microdados de viagens a serviço do Portal da Transparência (ano-base 2023).

## Notebooks

1. `1_exploracao_passo_a_passo_viagens_2023.ipynb` — inspeção, limpeza e cruzamento das tabelas (`Viagem`, `Passagem`, `Trecho`, `Pagamento`).
2. `2_etl_analise_viagens_publicas_2023.ipynb` — estruturação do fluxo de extração, transformação e agregação.

## Base de Dados (`banco/`)

Por ultrapassarem o limite de tamanho do GitHub (95 MB a 465 MB por CSV), os arquivos brutos em `banco/` são mantidos apenas localmente (`.gitignore`).

Para reproduzir localmente, baixe os arquivos do ano de **2023** no [Portal da Transparência — Viagens a Serviço](https://portaldatransparencia.gov.br/download-de-dados/viagens) e extraia em `banco/`:
- `2023_Viagem.csv`
- `2023_Passagem.csv`
- `2023_Trecho.csv`
- `2023_Pagamento.csv`
