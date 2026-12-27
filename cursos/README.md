# Cursos — Trilhas de Especialização em Dados, Estatística & Matemática

Esta trilha reúne projetos práticos e cadernos de estudo desenvolvidos em cursos livres voltados à formação de base sólida em **Matemática Aplicada, Estatística Inferencial e Engenharia/Análise de Dados Públicos**.

---

## Visão Geral & Propósito

Antes de construir modelos preditivos ou arquitetar Data Warehouses corporativos, é indispensável dominar os três pilares que sustentam qualquer decisão baseada em dados:
1. **Raciocínio Matemático:** compreender por que funções, matrizes, conjuntos e derivadas aparecem no dia a dia de SQL, KPIs e otimização de algoritmos.
2. **Rigor Estatístico:** saber diferenciar ruído de sinal, calcular variabilidade, construir intervalos de confiança e validar hipóteses antes de afirmar uma tendência.
3. **Manipulação de Dados Reais:** enfrentar bases públicas volumosas, com múltiplas tabelas relacionadas, encoding legado e inconsistências estruturais.

---

## Módulos da Trilha

| Módulo | Foco Técnico & Competências | Artefatos | Stack Principal |
| :--- | :--- | :---: | :--- |
| [`matematica-para-ciencia-de-dados/`](./matematica-para-ciencia-de-dados/) | Scripts comentados com foco em negócio: aritmética, conjuntos e lógica, vetores e matrizes, funções, limites e derivadas | 5 scripts `.py` | `Python` `math` |
| [`estatistica/`](./estatistica/) | Fundamentos estatísticos (278 células), distribuições de probabilidade (`Bernoulli`, `Binomial`), erro padrão, ICs e testes de hipóteses | 4 notebooks | `SciPy` `Plotly` `Seaborn` `Scikit-learn` |
| [`analise-viagens-publicas-2023/`](./analise-viagens-publicas-2023/) | Exploração passo a passo e pipeline ETL sobre microdados abertos de viagens a serviço do Portal da Transparência (2023) | 2 notebooks + guia de dados | `Pandas` `NumPy` `Plotly` `Seaborn` `Scikit-learn` |

---

## Fluxo de Evolução Recomendado

```mermaid
flowchart LR
    A["1. Matemática Aplicada<br/>matematica-para-ciencia-de-dados"] --> B["2. Estatística & Inferência<br/>estatistica"]
    B --> C["3. ETL & Dados Abertos (2023)<br/>analise-viagens-publicas-2023"]
```

---

## Como Reproduzir

```bash
pip install pandas numpy scipy matplotlib seaborn plotly scikit-learn jupyter
```

Entre na pasta de interesse e execute os scripts `.py` diretamente ou abra os cadernos com `jupyter notebook`.
