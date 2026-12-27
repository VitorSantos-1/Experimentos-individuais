# Fundamentos em Python, Análise de Dados & Case de Varejo

Trilha completa e sequencial com **20 notebooks práticos**, desenhada para construir fluência progressiva em Python — partindo da sintaxe básica e estruturas de dados até manipulação avançada com **Pandas**, visualização estatística com **Seaborn/Plotly**, modelagem preditiva com **Scikit-learn/XGBoost** e automações aplicadas ao varejo.

---

## Estrutura da Jornada em 3 Blocos

### Bloco 1 — Fundamentos da Linguagem (`01` a `12`)
| Notebook | Tema Central |
| :--- | :--- |
| `01_tipos_de_dados.ipynb` | Números, strings, variáveis, entrada de dados e detecção de tipos |
| `02_operadores_aritmeticos.ipynb` | Operadores, ordem de precedência e conversão de variáveis |
| `03_condicionais.ipynb` | Comparadores lógicos, estruturas `if-else` e condicionais aninhados (`if-elif-else`) |
| `04_gabarito_lista_exercicio.ipynb` | Resolução comentada da lista inicial de exercícios |
| `05_repeticoes.ipynb` | Laços `for`, `range`, acumuladores e cálculos incrementais |
| `06_tuplas.ipynb` | Estrutura imutável, indexação e funções com tuplas |
| `07_listas_simples.ipynb` | Declaração, fatiamento, métodos de lista e condicionais |
| `08_listas_compostas.ipynb` | Matrizes e listas aninhadas com iteração multidimensional |
| `09_dicionarios.ipynb` | Estrutura chave-valor, manipulação e iteração com `for` |
| `10_funcoes.ipynb` | Definição de funções, parâmetros, escopo e programa principal |
| `11_lista_revisao.ipynb` & `12_gabarito_lista_extra.ipynb` | Consolidação prática de lógica e programação |

### Bloco 2 — Análise de Dados & Estudo de Caso de Varejo (`13` a `15`)
| Notebook | Células | Conteúdo & Bibliotecas |
| :--- | :---: | :--- |
| `13_pandas_inicio.ipynb` | 19 | Introdução à biblioteca **Pandas**: leitura de bases, filtros e exploração inicial |
| `14_pandas_e_seaborn.ipynb` | 33 | Cruzamento de análises tabulares em **Pandas** com gráficos estatísticos em **Seaborn** |
| `15_case_varejo.ipynb` | 43 | **Case completo de varejo:** tratamento de valores nulos, filtragem de negócio, `join` entre múltiplas bases e visualizações com `matplotlib`, `seaborn` e `plotly` |

### Bloco 3 — Modelagem Preditiva, Validação & Extras de Varejo (`16`, `18`, `19` + `extra_*`)
| Notebook | Células | Conteúdo & Bibliotecas |
| :--- | :---: | :--- |
| `16_machine_learning.ipynb` | 32 | Tratamento de base, preparação de features e treinamento de modelo preditivo (`sklearn`, `plotly`, `seaborn`) |
| `18_machine_learning_modeling_python.ipynb` | 40 | **Test Design**, comparação de técnicas, seleção de `DecisionTreeRegressor (DTR)` e **otimização de hiperparâmetros** (`sklearn`, `xgboost`) |
| `19_validacao.ipynb` | 44 | Preparação multi-arquivo e etapa de **Modeling & Evaluation** (`sklearn`, `pandas`, `numpy`) |
| `extra_01_planilha_de_meta.ipynb` | 2 | Automação de leitura/tratamento de planilhas de metas em Excel (`openpyxl`, `tqdm`, `logging`) |
| `extra_02_orcamento_para_analise.ipynb` | 1 | Preparação e padronização de base orçamentária para análise (`pandas`, `numpy`, `pathlib`) |

---

## Como Executar

```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn xgboost openpyxl jupyter
jupyter notebook
```
