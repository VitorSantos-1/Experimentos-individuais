# Experimentos Individuais — Laboratório de Estudos, Ciência de Dados & Protótipos

Repositório que centraliza estudos aplicados, trilhas de formação acadêmica, experimentos exploratórios e protótipos funcionais em **Python**, **R**, **Estatística Inferencial**, **Engenharia de Dados**, **Inteligência Artificial** e **Machine Learning**.

> **Nota de confidencialidade:** todas as bases de dados versionadas neste repositório são públicas (Portal da Transparência, dados acadêmicos clássicos, preços de combustíveis) ou sintéticas/anonimizadas para estudo. Nenhuma credencial ou base real de operação comercial foi incluída aqui.

---

## Visão Geral

Projetos de produção em Engenharia de Dados, BI e Aplicações Web não surgem do nada: eles se apoiam em experimentação contínua, validação matemática, domínio estatístico e provas de conceito rápidas.

O **Experimentos Individuais** funciona como a base técnica e o laboratório de P&D pessoal do portfólio. Em vez de manter cadernos e scripts dispersos em pastas isoladas, este repositório organiza toda a evolução técnica em **cinco trilhas temáticas**, documentando o contexto, a abordagem matemática/computacional e as bibliotecas utilizadas em cada experimento.

---

## Contexto e Propósito do Laboratório

Durante a jornada entre a operação administrativa/comercial e a especialização em **Ciência de Dados e Engenharia de Dados**, centenas de exercícios, análises exploratórias, simulações estatísticas e protótipos de modelos preditivos são construídos.

Quando esse acervo fica espalhado sem estrutura, perde-se rastreabilidade, reprodutibilidade e clareza técnica. A organização deste repositório transforma esses estudos em **ativos técnicos auditáveis**, mostrando na prática como os fundamentos (álgebra, cálculo, probabilidade, estatística e lógica de programação) se conectam diretamente a pipelines ETL, modelos de ML/Deep Learning e aplicações de NLP.

---

## O Problema que Resolve

- **Dispersão de notebooks e scripts:** unifica cursos livres, disciplinas da faculdade, listas de prática em Python, análises em R e protótipos avulsos sob uma única arquitetura navegável.
- **Lacuna entre teoria e prática:** conecta conceitos formais (Teorema de Bayes, PCA/SVD, backpropagation, testes de hipótese, lógica fuzzy) a implementações executáveis em código.
- **Reprodutibilidade de experimentos:** padroniza nomes de arquivos, isola datasets gigantes no `.gitignore` com instruções claras de obtenção e documenta as dependências de cada trilha.

---

## Arquitetura das Trilhas

```mermaid
flowchart LR
    A["1. Base Computacional & Matemática\nfundamentos-python/ · matematica-para-ciencia-de-dados/"] --> B["2. Estatística & Análise Exploratória\ncursos/estatistica/ · estudos-r/ · analise-exploratoria-de-dados/"]
    B --> C["3. Engenharia & Dados Públicos\ncursos/analise-viagens-publicas-2023/ · engenharia-de-dados/"]
    C --> D["4. IA, Machine Learning & Protótipos\ninteligencia-artificial/ · machine-learning/ · scripts-python/"]
```

---

## Mapa Completo das Trilhas

| Trilha | Escopo & Propósito | Quantidade de Artefatos | Stack Principal | Acesso |
| :--- | :--- | :--- | :--- | :---: |
| **Cursos Livres** | Trilha aplicada de dados públicos, estatística inferencial e matemática para DS | 6 notebooks + 5 scripts `.py` | `Python` `Pandas` `SciPy` `Plotly` | [`cursos/`](./cursos/) |
| **Faculdade (Ciência de Dados)** | Laboratórios de graduação em EDA, Engenharia de Dados, IA e ML/Deep Learning | 15 notebooks + 4 datasets | `Scikit-learn` `TensorFlow` `PyTorch` `Prince` | [`faculdade/`](./faculdade/) |
| **Fundamentos Python & Dados** | Jornada progressiva do básico (tipos/loops) até Pandas, Seaborn, ML e casos de varejo | 20 notebooks | `Python` `Pandas` `Seaborn` `XGBoost` | [`fundamentos-python/`](./fundamentos-python/) |
| **Estudos em R** | Simulações probabilísticas, amostragem, intervalos de confiança, testes de hipótese e trabalhos | 20 scripts `.R` / `.r` | `R` `dplyr` `ggplot2` `DescTools` | [`estudos-r/`](./estudos-r/) |
| **Scripts Python & NLP** | Protótipos funcionais: classificador de sentimentos com BERT (Streamlit) e automação RPA | 7 scripts `.py` | `Streamlit` `Transformers (BERT)` `PyAutoGUI` | [`scripts-python/`](./scripts-python/) |
| **Bases Compartilhadas** | Datasets públicos leves e artefatos visuais de apoio (ex.: `datatran2024.csv`) | CSV + PNG | `CSV` `Matplotlib` | [`data/`](./data/) |

---

## Experimentos e Projetos em Destaque

### 1. ETL & Análise de Viagens Públicas 2023 (`cursos/analise-viagens-publicas-2023/`)
Exploração passo a passo e pipeline ETL sobre microdados abertos de viagens a serviço do Portal da Transparência (`Viagem`, `Passagem`, `Trecho` e `Pagamento` — ~1,1 GB localmente, protegidos via `.gitignore`), cruzando gastos, trechos e padrões de deslocamento com `Pandas`, `Plotly` e `Seaborn`.

### 2. Trilha Completa de Estatística Aplicada (`cursos/estatistica/`)
Conjunto robusto cobrindo desde fundamentos estatísticos (notebook consolidado de **278 células** com funções auxiliares e visualização) até distribuições de probabilidade (`Bernoulli`, `Binomial`, `SciPy`), intervalos de confiança, erro padrão e testes de hipóteses em case real.

### 3. Machine Learning & Deep Learning: do NumPy ao TensorFlow/PyTorch (`faculdade/machine-learning/`)
Evolução completa em 7 notebooks:
- Teorema de Bayes e modelos paramétricos/não-paramétricos (`scipy`, `statsmodels`);
- Clusterização com K-Means e classificação com Naive Bayes & Regressão Logística;
- Redução de dimensionalidade com **PCA e SVD**;
- Implementação de **Rede Neural (XOR) do zero apenas com NumPy** (forward pass, derivadas e backpropagation);
- Redes neurais em **Keras/TensorFlow** e comparativo de arquiteturas **MLP, CNN e RNN** em **TensorFlow e PyTorch**.

### 4. Estatística Inferencial & Simulação em R (`estudos-r/`)
18 roteiros práticos e 2 trabalhos completos em R cobrindo simulações de probabilidade, dimensionamento de amostra, funções densidade de probabilidade (FDP), intervalos de confiança, testes de hipóteses e abordagem de significância de R. A. Fisher com `dplyr`, `ggplot2` e `DescTools`.

### 5. Analisador de Sentimentos em Português com BERT + Streamlit (`scripts-python/`)
Aplicação web interativa (`sistema_avaliacao_cliente.py`) que classifica sentimentos de avaliações de clientes em língua portuguesa utilizando `transformers.pipeline` (BERT), acompanhada de scripts de automação RPA (`pyautogui` + `pandas`).

### 6. Fundamentos em Python para Dados & Case de Varejo (`fundamentos-python/`)
Trilha de 20 notebooks estruturada em sequência didática (`01` a `19` + extras), evoluindo da lógica pura em Python para manipulação de DataFrames (`Pandas`), visualização (`Seaborn`, `Plotly`), estudo de caso de varejo (`15_case_varejo.ipynb`), tuning de hiperparâmetros com `XGBoost`/`DecisionTreeRegressor` (`18_machine_learning_modeling_python.ipynb`) e validação de modelos.

---

## Stack Tecnológica

`Python 3` · `R` · `Jupyter Notebook` · `Pandas` · `NumPy` · `SciPy` · `Statsmodels` · `Scikit-learn` · `XGBoost` · `TensorFlow / Keras` · `PyTorch` · `Hugging Face Transformers (BERT)` · `Streamlit` · `Matplotlib` · `Seaborn` · `Plotly` · `dplyr` · `ggplot2`

---

## Como Reproduzir Localmente

```bash
git clone https://github.com/VitorSantos-1/Experimentos-individuais.git
cd Experimentos-individuais

# Crie e ative um ambiente virtual Python
python -m venv .venv
.venv\Scripts\activate

# Instale as bibliotecas base para os notebooks
pip install jupyter pandas numpy matplotlib seaborn plotly scikit-learn scipy statsmodels
```

> **Observação:** trilhas específicas como `faculdade/machine-learning/` (`tensorflow`, `torch`), `scripts-python/` (`streamlit`, `transformers`) e `faculdade/analise-exploratoria-de-dados/` (`prince`) requerem a instalação dos pacotes específicos descritos em seus respectivos `README.md`.

---

## Estrutura do Repositório

```text
Experimentos-individuais/
├── cursos/
│   ├── analise-viagens-publicas-2023/
│   ├── estatistica/
│   └── matematica-para-ciencia-de-dados/
├── faculdade/
│   ├── analise-exploratoria-de-dados/
│   ├── engenharia-de-dados/
│   ├── inteligencia-artificial/
│   └── machine-learning/
├── fundamentos-python/
├── estudos-r/
├── scripts-python/
├── data/
├── docs/
├── .gitignore
└── README.md
```

---

## Autor

**José Vitor Santos Pinheiro** — Análise de Dados, Business Intelligence & Engenharia de Dados (Varejo, Indústria e Distribuição).  
Contato: vytorsantt@gmail.com
