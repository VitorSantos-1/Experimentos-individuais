# Estudos em R — Probabilidade, Inferência Estatística & Análise de Dados

Coletânea de **18 roteiros práticos (`1.r` a `18.R`)** e **2 trabalhos completos (`1° trabalho.R`, `trabalho 2.R`)** em linguagem **R**, cobrindo simulação probabilística, estatística descritiva, visualização com `ggplot2`, dimensionamento de amostras, intervalos de confiança e testes de hipóteses.

---

## Visão Geral

O **R** é uma das linguagens mais expressivas para estatística inferencial e modelagem exploratória. Os scripts desta pasta evoluem de experimentos simples de probabilidade até simulações populacionais com 1 milhão de registros e testes formais de significância estatística.

---

## Organização Temática dos Scripts

### 1. Probabilidade & Simulações Estocásticas (`1.r` a `6.r`)
| Script | Linhas | Conceito & Aplicação |
| :--- | :---: | :--- |
| `1.r` & `5.r` | 6 / 14 | Simulação de 100 lançamentos de moeda usando `sample()` e distribuição binomial (`rbinom`) |
| `2.r` & `3.r` | 10 / 14 | Data frames simulados de exames clínicos e cálculo de probabilidade de peças defeituosas por fornecedor |
| `4.r` | 40 | Manipulação tabular com `dplyr` e visualização com `ggplot2` |
| `6.r` | 14 | Estudo de caso de marketing digital comparando conversão entre **Campanha A** e **Campanha B** (1.000 impressões cada) |

### 2. Estatística Descritiva & Visualização (`7.r` a `10.R`)
| Script | Linhas | Conceito & Aplicação |
| :--- | :---: | :--- |
| `7.r` & `8.R` | 66 / 183 | Análises produtivas e estatísticas descritivas detalhadas com `dplyr`, `DescTools`, `ggplot2` e `scales` |
| `9.R` | 65 | Modelagem e visualização de relação entre variáveis com `ggplot2` |
| `10.R` | 128 | Exploração estatística completa do dataset clássico `mtcars` (cilindros, peso, consumo e transmissão) |

### 3. Amostragem, FDP, Intervalos de Confiança & Testes (`11.R` a `18.R`)
| Script | Linhas | Conceito & Aplicação |
| :--- | :---: | :--- |
| `11.R` & `13.R` | 100 / 129 | Cálculo de tamanho amostral ($z = 1,96$ para 95% de confiança, $p = 0,5$) e simulação de estimativas |
| `12.R` | 77 | Definição e plotagem de **Função Densidade de Probabilidade (FDP)** |
| `14.R` & `15.R` | 77 / 59 | **Intervalos de Confiança** aplicados a pesquisa de satisfação e simulação populacional ($N = 1.000.000$, `set.seed(123)`) |
| `16.R`, `17.R` & `18.R` | 46 / 81 / 30 | Testes estatísticos entre grupo tratamento/controle, abordagem de **significância de R. A. Fisher** e comparação de médias amostra vs. população |

### 4. Trabalhos Consolidados
- **`1° trabalho.R`** (217 linhas): análise completa estruturada com `dplyr` e pipeline estatístico.
- **`trabalho 2.R`** (69 linhas): ingestão de base externa via URL e exploração estatística integrada.

---

## Como Executar

Abra os scripts no **RStudio** ou no **VS Code** após instalar os pacotes necessários:

```r
install.packages(c("dplyr", "ggplot2", "scales", "DescTools"))
```
