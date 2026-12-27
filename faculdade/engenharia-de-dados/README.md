# Engenharia de Dados — ETL vs. ELT na Prática

Experimento prático comparando as duas principais arquiteturas de ingestão, movimentação e transformação de dados em pipelines analíticos e Data Warehouses modernos.

---

## Visão Geral & Contexto Arquitetural

A escolha entre **ETL (Extract, Transform, Load)** e **ELT (Extract, Load, Transform)** define onde o processamento pesado acontece, quanto custa manter a esteira e quão rápido o dado bruto fica disponível para auditoria ou reprocessamento:

- **ETL (Transforma antes de carregar):** ideal quando há restrições rígidas de privacidade/anonimização antes da persistência ou quando o banco de destino tem recursos computacionais limitados.
- **ELT (Carrega bruto e transforma no destino):** padrão dominante em arquiteturas analíticas modernas (Data Lakes / Cloud Data Warehouses), permitindo preservar o dado bruto (*raw*) e evoluir regras de negócio sem perder histórico.

```mermaid
flowchart LR
    subgraph ETL["Fluxo ETL (Transforma em Staging/Memória)"]
        E1["Extração"] --> T1["Limpeza & Regras em Python"] --> L1["Carga Estruturada no DW"]
    end
    subgraph ELT["Fluxo ELT (Transforma no Destino)"]
        E2["Extração"] --> L2["Carga Bruta (Raw Layer)"] --> T2["Transformação Analítica no DW"]
    end
```

---

## Conteúdo do Experimento (`ETL_vs_ELT.ipynb`)

Notebook estruturado em **11 células** (`pandas`, `numpy`, `time`, `matplotlib`):
1. **Extração dos dados:** geração/leitura de registros transacionais simulados.
2. **Pipeline ETL:** aplica limpeza, padronização e agregações em memória antes da gravação final, cronometrando o tempo de processamento.
3. **Pipeline ELT:** persiste a camada bruta primeiro e executa as transformações após a carga, comparando tempos e comportamento.
4. **Análise Comparativa:** visualização dos resultados e síntese dos trade-offs arquiteturais.

---

## Como Executar

```bash
pip install pandas numpy matplotlib jupyter
jupyter notebook ETL_vs_ELT.ipynb
```
