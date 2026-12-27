# Fundamentos em Python, Análise de Dados & Case de Varejo

Trilha completa e sequencial com **20 notebooks práticos**, desenhada para construir fluência progressiva em Python — partindo da lógica de programação e estruturas nativas até manipulação avançada de DataFrames com **Pandas**, visualização estatística com **Seaborn/Plotly**, modelagem preditiva com **Scikit-learn/XGBoost** e automações aplicadas ao varejo.

---

## Visão Geral

Esta trilha representa a ponte prática entre aprender a programar e resolver problemas reais de negócio. A evolução é organizada em **três blocos didáticos** mais um conjunto de experimentos extras voltados à rotina comercial de metas e orçamento.

---

## Bloco 1 — Fundamentos da Linguagem (`01` a `12`)

| Notebook | Células | Conceitos & Estruturas Trabalhadas |
| :--- | :---: | :--- |
| `01_tipos_de_dados.ipynb` | 70 | Tipos primitivos, números, variáveis, `input()` e detecção de tipos (`types`) |
| `02_operadores_aritmeticos.ipynb` | 76 | Operadores aritméticos, ordem de precedência e conversão de variáveis |
| `03_condicionais.ipynb` | 66 | Comparadores lógicos, `if-else` e condicionais aninhados (`if-elif-else`) |
| `04_gabarito_lista_exercicio.ipynb` | 10 | Resolução comentada dos primeiros exercícios de fixação |
| `05_repeticoes.ipynb` | 56 | Laços `for`, manipulação de `range`, acumuladores e cálculos incrementais |
| `06_tuplas.ipynb` | 46 | Tuplas imutáveis, fatiamento, propriedades e funções auxiliares |
| `07_listas_simples.ipynb` | 49 | Declaração, métodos de lista, ordenação e condicionais com listas |
| `08_listas_compostas.ipynb` | 28 | Listas aninhadas (estruturas bidimensionais) e iteração composta |
| `09_dicionarios.ipynb` | 49 | Estrutura chave-valor, manipulação de registros e laços sobre dicionários |
| `10_funcoes.ipynb` | 43 | Definição de funções (`def`), parâmetros, retorno e organização do programa principal |
| `11_lista_revisao.ipynb` & `12_gabarito_lista_extra.ipynb` | 10 / 47 | Baterias consolidadas de revisão lógica |

---

## Bloco 2 — Análise de Dados & Estudo de Caso de Varejo (`13` a `15`)

| Notebook | Células | Conteúdo & Bibliotecas |
| :--- | :---: | :--- |
| `13_pandas_inicio.ipynb` | 19 | Introdução ao **Pandas**: carga de bases tabulares, inspeção e filtragem inicial |
| `14_pandas_e_seaborn.ipynb` | 33 | Integração de análises tabulares em **Pandas** com visualizações estatísticas em **Seaborn** |
| `15_case_varejo.ipynb` | 43 | **Estudo de Caso de Varejo:** tratamento de valores nulos, validação de preços, `join` entre base de vendas e cadastro de clientes e geração de gráficos (`matplotlib`, `seaborn`, `plotly`) |

---

## Bloco 3 — Modelagem Preditiva, Validação & Extras de Varejo (`16`, `18`, `19` + `extra_*`)

| Notebook | Células | Conteúdo & Bibliotecas |
| :--- | :---: | :--- |
| `16_machine_learning.ipynb` | 32 | Tratamento, preparação de variáveis e treinamento de modelo supervisionado (`sklearn`, `plotly`, `seaborn`) |
| `18_machine_learning_modeling_python.ipynb` | 40 | **Test Design**, comparação de técnicas, seleção de `DecisionTreeRegressor (DTR)` e **otimização de hiperparâmetros** (`sklearn`, `xgboost`) |
| `19_validacao.ipynb` | 44 | Preparação multi-arquivo (*Data Preparation*) e etapa de **Modeling & Evaluation** (`sklearn`, `pandas`, `numpy`) |
| `extra_01_planilha_de_meta.ipynb` | 2 | Automação de leitura e tratamento de planilhas de metas comerciais em Excel (`openpyxl`, `tqdm`, `logging`) |
| `extra_02_orcamento_para_analise.ipynb` | 1 | Preparação e padronização de base orçamentária para análise (`pandas`, `numpy`, `pathlib`) |

---

## Como Executar

```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn xgboost openpyxl jupyter
jupyter notebook
```
