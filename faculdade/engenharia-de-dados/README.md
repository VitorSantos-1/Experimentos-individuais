# Engenharia de Dados — ETL vs. ELT

Experimento prático comparando as duas principais arquiteturas de movimentação e transformação de dados em pipelines analíticos e Data Warehouses modernos.

---

## Contexto Arquitetural

A escolha entre **ETL (Extract, Transform, Load)** e **ELT (Extract, Load, Transform)** impacta diretamente latência de ingestão, custo computacional, governança e flexibilidade de reprocessamento:

```mermaid
flowchart LR
    subgraph ETL["Fluxo ETL (Transforma antes de carregar)"]
        E1["Extração"] --> T1["Transformação em Memória/Staging"] --> L1["Carga no DW"]
    end
    subgraph ELT["Fluxo ELT (Carrega bruto e transforma no destino)"]
        E2["Extração"] --> L2["Carga Bruta (Raw/Lake)"] --> T2["Transformação no DW/Engine"]
    end
```

---

## Conteúdo do Notebook

- **`ETL_vs_ELT.ipynb`** (11 células — `pandas`, `numpy`, `time`, `matplotlib`):
  1. **Extração dos dados** simulando volume transacional.
  2. **Implementação ETL:** aplica limpeza, regras e agregações antes da carga final, medindo tempo e perfil de execução.
  3. **Implementação ELT:** realiza a carga direta da camada bruta e executa as transformações após a persistência.
  4. **Comparativo:** análise visual e prática de prós, contras e cenários ideais de adoção.

---

## Como Executar

```bash
pip install pandas numpy matplotlib jupyter
jupyter notebook ETL_vs_ELT.ipynb
```
