# Faculdade — Laboratórios de Graduação em Ciência de Dados

Cadernos práticos, estudos dirigidos e implementações acadêmicas desenvolvidas ao longo das disciplinas de graduação em **Ciência de Dados e Inteligência Artificial**.

---

## Visão Geral

Esta trilha documenta a aplicação prática dos conceitos teóricos de sala de aula em código executável — indo desde análise exploratória de dados quantitativos e qualitativos, comparação arquitetural de pipelines de dados (`ETL vs ELT`), algoritmos clássicos de Inteligência Artificial até a construção de redes neurais do zero em NumPy e arquiteturas profundas em TensorFlow e PyTorch.

---

## Disciplinas & Módulos

| Disciplina | Foco Técnico | Notebooks | Bibliotecas & Ferramentas |
| :--- | :--- | :---: | :--- |
| [`analise-exploratoria-de-dados/`](./analise-exploratoria-de-dados/) | Estatística descritiva, limpeza, outliers, histogramas KDE e Análise de Correspondência (CA) | 5 | `Pandas` `Seaborn` `Plotly` `SciPy` `Prince` |
| [`engenharia-de-dados/`](./engenharia-de-dados/) | Comparação prática entre pipelines **ETL** e **ELT** (fluxo, tempo e transformação) | 1 | `Pandas` `NumPy` `Matplotlib` |
| [`inteligencia-artificial/`](./inteligencia-artificial/) | Busca em árvore (BFS, DFS, heurística gulosa) e sistema de **Lógica Fuzzy** | 2 | `collections` `NumPy` `Matplotlib` |
| [`machine-learning/`](./machine-learning/) | Bayes, K-Means, Naive Bayes, Regressão Logística, PCA/SVD, XOR em NumPy, Keras e PyTorch (MLP/CNN/RNN) | 7 | `Scikit-learn` `Statsmodels` `TensorFlow/Keras` `PyTorch` |

---

## Bases de Dados Compartilhadas (`banco/`)

Os módulos de **Inteligência Artificial** e **Machine Learning** incluem uma pasta `banco/` com datasets leves para reprodução imediata:
- `kmeans-dataset1.csv` — base numérica para experimentos de clusterização.
- `medical-dataset1.csv` e `pima-dataset1.csv` — dados clínicos para classificação e redes neurais (diabetes).
- `poscomp-dataset1.csv` — registros de apoio acadêmico.
