# Faculdade — Laboratórios de Graduação em Ciência de Dados

Cadernos práticos, estudos dirigidos e implementações acadêmicas desenvolvidas ao longo das disciplinas de graduação em **Ciência de Dados e Inteligência Artificial**.

---

## Visão Geral

Esta trilha documenta a aplicação prática dos fundamentos teóricos da graduação em código executável e reproduzível — cobrindo desde análise exploratória de dados quantitativos e qualitativos, comparação arquitetural de pipelines (`ETL vs ELT`), algoritmos clássicos de busca e lógica fuzzy em IA, até a construção de redes neurais do zero em NumPy e arquiteturas profundas em **TensorFlow/Keras** e **PyTorch**.

---

## Conexão entre as Disciplinas

```mermaid
flowchart LR
    A["Análise Exploratória de Dados<br/>EDA, Limpeza, Outliers e CA"] --> B["Engenharia de Dados<br/>Arquitetura ETL vs. ELT"]
    A --> C["Inteligência Artificial<br/>Busca em Árvore e Lógica Fuzzy"]
    B --> D["Machine Learning & Deep Learning<br/>Bayes, K-Means, PCA, NumPy, Keras e PyTorch"]
    C --> D
```

---

## Disciplinas & Módulos

| Disciplina | Foco Técnico & Competências | Notebooks | Bibliotecas & Ferramentas |
| :--- | :--- | :---: | :--- |
| [`analise-exploratoria-de-dados/`](./analise-exploratoria-de-dados/) | Estatística descritiva, auditoria de qualidade, outliers, histogramas KDE e Análise de Correspondência Simples (CA) | 5 | `Pandas` `Seaborn` `Plotly` `SciPy` `Prince` |
| [`engenharia-de-dados/`](./engenharia-de-dados/) | Comparação prática e arquitetural entre pipelines **ETL** e **ELT** (fluxo, memória e latência) | 1 | `Pandas` `NumPy` `Matplotlib` |
| [`inteligencia-artificial/`](./inteligencia-artificial/) | Algoritmos de busca em espaço de estados (BFS, DFS, heurística gulosa) e sistema de **Lógica Fuzzy** | 2 | `collections` `NumPy` `Matplotlib` |
| [`machine-learning/`](./machine-learning/) | Bayes, K-Means, Naive Bayes, Regressão Logística, PCA/SVD, XOR em NumPy, Keras e PyTorch (MLP/CNN/RNN) | 7 | `Scikit-learn` `Statsmodels` `TensorFlow/Keras` `PyTorch` |

---

## Bases de Dados Compartilhadas (`banco/`)

Os módulos de **Inteligência Artificial** e **Machine Learning** incluem uma pasta `banco/` com datasets leves para reprodução imediata dos experimentos:
- `kmeans-dataset1.csv` — base numérica para experimentos de clusterização.
- `medical-dataset1.csv` e `pima-dataset1.csv` — dados clínicos para classificação e redes neurais (predição de diabetes).
- `poscomp-dataset1.csv` — registros de apoio acadêmico.
