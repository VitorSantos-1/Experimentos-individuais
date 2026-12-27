# Inteligência Artificial — Busca em Espaço de Estados & Lógica Fuzzy

Laboratório prático com implementações fundamentais de **IA Simbólica e Computação Flexível**, cobrindo algoritmos clássicos de busca em grafos/árvores, heurísticas gulosas e sistemas de inferência baseados em Lógica Fuzzy.

---

## Visão Geral & Aplicações

Antes do predomínio do aprendizado estatístico profundo, muitos problemas de decisão, roteirização e atendimento exigem **busca determinística em espaços de estados** ou **modelagem de incerteza linguística** (onde fronteiras rígidas de `if/else` falham). Este módulo implementa ambos os paradigmas de forma didática e visual.

---

## Notebooks do Módulo

| Notebook | Células | Técnicas, Algoritmos & Conceitos | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `01_busca_em_arvore_bfs_dfs_e_heuristica_gulosa.ipynb` | 10 | **Breadth-First Search (BFS)** com fila (`collections.deque`), **Depth-First Search (DFS)** e **Heurística Gulosa** aplicada ao problema clássico do troco (comparando busca exaustiva vs. escolha localmente ótima) | `collections` |
| `02_sistema_logica_fuzzy_atendimento.ipynb` | 12 | Sistema de **Lógica Fuzzy** para avaliação de atendimento: definição de funções de pertinência (*tempo de espera*, qualidade), fuzzificação de variáveis contínuas e plotagem das curvas de grau de pertinência | `numpy` `matplotlib` |

---

## Bases de Apoio (`banco/`)

A pasta `banco/` armazena datasets de suporte utilizados nos exercícios da disciplina (`kmeans-dataset1.csv`, `medical-dataset1.csv`, `pima-dataset1.csv`, `poscomp-dataset1.csv`).

---

## Como Executar

```bash
pip install numpy matplotlib jupyter
jupyter notebook
```
