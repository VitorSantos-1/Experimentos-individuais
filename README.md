# Experimentos Individuais — Laboratório de Estudos, Ciência de Dados & Protótipos

Repositório que centraliza estudos aplicados, trilhas de formação acadêmica, experimentos exploratórios e protótipos funcionais em **Python**, **R**, **Estatística Inferencial**, **Engenharia de Dados**, **Inteligência Artificial** e **Machine Learning**. Funciona como o laboratório técnico de pesquisa e desenvolvimento que sustenta os projetos de produção do portfólio.

> **Nota de confidencialidade:** todas as bases de dados versionadas neste repositório são públicas (Portal da Transparência, datasets acadêmicos clássicos, preços regionais de combustíveis) ou sintéticas/anonimizadas para estudo. Nenhuma credencial, chave de API ou base real de operação comercial foi incluída aqui.

---

## Visão Geral

Soluções robustas de Engenharia de Dados, Business Intelligence e Aplicações Analíticas nascem de experimentação contínua, domínio estatístico e validação prática de algoritmos.

O **Experimentos Individuais** consolida essa jornada em **cinco trilhas temáticas independentes e navegáveis**, cobrindo desde a lógica de programação e matemática aplicada até modelos de Machine Learning, redes neurais em TensorFlow/PyTorch, inferência estatística em R e aplicações de NLP com BERT.

---

## Contexto e Propósito do Laboratório

Durante a evolução entre a atuação analítica no varejo e a especialização em **Ciência de Dados e Engenharia de Dados**, centenas de cadernos Jupyter, simulações estatísticas e scripts de prova de conceito são produzidos.

Quando esse material permanece espalhado em pastas locais sem padronização, perde-se rastreabilidade, reprodutibilidade e clareza técnica. Ao estruturar este acervo com documentação detalhada por módulo, cada experimento passa a demonstrar **como a teoria se traduz em código limpo, análise estatística rigorosa e valor analítico**.

---

## O Problema que Resolve

- **Dispersão de estudos e provas de conceito:** unifica cursos livres, disciplinas da graduação, listas de prática em Python, análises em R e protótipos avulsos sob uma arquitetura única e coesa.
- **Distância entre teoria acadêmica e aplicação prática:** conecta conceitos formais (Teorema de Bayes, PCA/SVD, retropropagação, testes de hipótese, lógica fuzzy) a implementações executáveis e comentadas.
- **Reprodutibilidade de ambiente e dados:** padroniza nomenclaturas, isola datasets pesados no `.gitignore` com instruções objetivas de obtenção e documenta bibliotecas e fluxos de execução em cada pasta.

---

## Público e Como Navegar

- **Recrutadores & Lideranças Técnicas:** podem inspecionar diretamente a profundidade técnica em estatística (`cursos/estatistica/`), modelagem de redes neurais (`faculdade/machine-learning/`) ou protótipos NLP (`scripts-python/`).
- **Analistas & Estudantes:** encontram trilhas sequenciais comentadas do básico ao avançado em Python (`fundamentos-python/`), Matemática (`cursos/matematica-para-ciencia-de-dados/`) e R (`estudos-r/`).
- **Conexão com Projetos de Produção:** experimentos aqui validados serviram de base conceitual para repositórios completos do portfólio, como [`etl-setorial-datawarehouse`](https://github.com/VitorSantos-1/etl-setorial-datawarehouse), [`analise-viagens-servidores-publicos`](https://github.com/VitorSantos-1/analise-viagens-servidores-publicos) e [`biblioteca_pandas`](https://github.com/VitorSantos-1/biblioteca_pandas).

---

## Arquitetura das Trilhas

```mermaid
flowchart LR
    A["1. Base Computacional & Matemática<br/>fundamentos-python e matematica-para-ciencia-de-dados"] --> B["2. Estatística & Análise Exploratória<br/>estatistica, estudos-r e analise-exploratoria"]
    B --> C["3. Engenharia & Dados Públicos<br/>analise-viagens-publicas-2023 e engenharia-de-dados"]
    C --> D["4. IA, Machine Learning & Protótipos<br/>inteligencia-artificial, machine-learning e scripts-python"]
```

---

## Mapa Completo das Trilhas

| Trilha | Escopo & Propósito | Quantidade de Artefatos | Stack Principal | Acesso |
| :--- | :--- | :--- | :--- | :---: |
| **Cursos Livres** | Trilha aplicada de dados públicos, estatística inferencial e matemática para Data Science | 6 notebooks + 5 scripts `.py` | `Python` `Pandas` `SciPy` `Plotly` | [`cursos/`](./cursos/) |
| **Faculdade (Ciência de Dados)** | Laboratórios de graduação em EDA, Engenharia de Dados, IA e ML/Deep Learning | 15 notebooks + 4 datasets | `Scikit-learn` `TensorFlow` `PyTorch` `Prince` | [`faculdade/`](./faculdade/) |
| **Fundamentos Python & Dados** | Jornada progressiva do básico (tipos/loops) até Pandas, Seaborn, ML e casos de varejo | 20 notebooks | `Python` `Pandas` `Seaborn` `XGBoost` | [`fundamentos-python/`](./fundamentos-python/) |
| **Estudos em R** | Simulações probabilísticas, amostragem, FDP, intervalos de confiança, testes de hipótese e trabalhos | 20 scripts `.R` / `.r` | `R` `dplyr` `ggplot2` `DescTools` | [`estudos-r/`](./estudos-r/) |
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
