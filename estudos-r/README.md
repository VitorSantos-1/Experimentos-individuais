# Estudos em R — Probabilidade, Inferência Estatística & Análise de Dados

Coletânea de **18 roteiros práticos (`1.r` a `18.R`)** e **2 trabalhos completos (`1° trabalho.R`, `trabalho 2.R`)** em linguagem **R**, cobrindo simulação probabilística, estatística descritiva, visualização com `ggplot2`, amostragem, intervalos de confiança e testes de hipóteses.

---

## Organização Temática dos Scripts

### 1. Probabilidade & Simulações (`1.r` a `6.r`)
- `1.r` & `5.r`: simulações estocásticas de lançamentos de moeda (`sample` e distribuição binomial `rbinom`).
- `2.r` & `3.r`: tabelas de contingência simuladas (exames clínicos) e probabilidade de peças defeituosas por fornecedor.
- `4.r`: manipulação com `dplyr` e visualização com `ggplot2` sobre conjunto simulado.
- `6.r`: estudo de caso de marketing digital comparando taxas de conversão entre **Campanha A** e **Campanha B**.

### 2. Estatística Descritiva & Visualização (`7.r` a `10.R`)
- `7.r` & `8.R`: análises produtivas e descritivas usando `dplyr`, `DescTools`, `ggplot2` e `scales` (183 linhas em `8.R`).
- `9.R`: visualização de regressão/tendência com `ggplot2`.
- `10.R`: exploração estatística completa do dataset clássico `mtcars` (128 linhas).

### 3. Amostragem, Intervalos de Confiança & Testes de Hipóteses (`11.R` a `18.R`)
- `11.R` & `13.R`: cálculo de tamanho amostral ($z = 1,96$ para 95% de confiança) e simulação de estimativas.
- `12.R`: construção e visualização de **Função Densidade de Probabilidade (FDP)**.
- `14.R` & `15.R`: **Intervalos de Confiança** aplicados a pesquisa de satisfação de clientes e simulação populacional ($N = 1.000.000$, `set.seed(123)`).
- `16.R`, `17.R` & `18.R`: testes estatísticos entre grupo de tratamento e controle, abordagem de significância estatística de **R. A. Fisher** e comparação entre média amostral e populacional.

### 4. Trabalhos Consolidados
- `1° trabalho.R` (217 linhas): análise completa estruturada com `dplyr` e pipeline estatístico.
- `trabalho 2.R` (69 linhas): carga de dados externos via URL e exploração estatística integrada.

---

## Como Executar

Recomenda-se abrir os scripts no **RStudio** ou via **VS Code (extensão R)** com os pacotes instalados:

```r
install.packages(c("dplyr", "ggplot2", "scales", "DescTools"))
```
