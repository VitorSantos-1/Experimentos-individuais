# Inteligência Artificial — Busca Clássica & Lógica Fuzzy

Laboratório prático com implementações fundamentais de **IA Simbólica e Computação Flexível**, cobrindo algoritmos de busca em espaço de estados e sistemas de inferência baseados em regras fuzzy.

---

## Notebooks do Módulo

| Notebook | Células | Técnicas & Conceitos Implementados | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `01_busca_em_arvore_bfs_dfs_e_heuristica_gulosa.ipynb` | 10 | **Breadth-First Search (BFS)** com fila (`deque`), **Depth-First Search (DFS)** e **Heurística Gulosa** aplicada ao problema clássico do troco | `collections` |
| `02_sistema_logica_fuzzy_atendimento.ipynb` | 12 | Modelagem de **Lógica Fuzzy** para qualidade de atendimento: construção de funções de pertinência (*tempo de espera*, avaliação) e visualização das curvas de grau de pertinência | `numpy` `matplotlib` |

---

## Bases de Apoio (`banco/`)

A pasta `banco/` armazena datasets de suporte utilizados nos exercícios da disciplina (`kmeans-dataset1.csv`, `medical-dataset1.csv`, `pima-dataset1.csv`, `poscomp-dataset1.csv`).

---

## Como Executar

```bash
pip install numpy matplotlib jupyter
jupyter notebook
```
