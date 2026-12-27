# Análise Exploratória de Dados (EDA)

Conjunto de **5 notebooks práticos** cobrindo técnicas essenciais de auditoria de dados, higienização, análise univariada/multivariada e estatística aplicada tanto a variáveis **quantitativas** quanto **qualitativas**.

---

## Visão Geral & Competências Desenvolvidas

A Análise Exploratória de Dados (EDA) é a etapa que evita conclusões enviesadas e modelos treinados sobre dados sujos. Este módulo exercita desde perguntas de negócio objetivas (duplicidades, dispersão por bandeira, outliers) até técnicas multivariadas para dados categóricos (**Teste Qui-Quadrado** e **Análise de Correspondência Simples**).

---

## Notebooks do Módulo

| Notebook | Células | Objetivo, Perguntas & Técnicas Aplicadas | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `01_estatistica_descritiva_iris.ipynb` | 3 | Exploração descritiva clássica e visualização comparativa multivariada sobre o dataset Iris | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |
| `02_analise_precos_combustiveis.ipynb` | 15 | Auditoria de qualidade e análise regional respondendo a 4 perguntas de negócio:<br/>1. Existem registros duplicados e quantos foram removidos?<br/>2. Qual a faixa de preço da gasolina em Arapiraca?<br/>3. Qual bandeira apresenta maior variabilidade?<br/>4. Quais outliers aparecem nos boxplots e onde estão os maiores desvios? | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |
| `03_limpeza_dados_filmes_series.ipynb` | 26 | Fluxo completo de pré-processamento: carregamento, inspeção estrutural (`info`, `describe`), tratamento de valores ausentes/tipos e visualizações exploratórias | `pandas` `numpy` `matplotlib` `seaborn` |
| `04_analise_exploratoria_funcionarios.ipynb` | 14 | Análise univariada de perfil organizacional: estatísticas descritivas, **histogramas** e estimativa de densidade por kernel (**KDE**) | `pandas` `numpy` `matplotlib` `seaborn` `io` |
| `05_analise_de_correspondencia.ipynb` | 14 | Análise multivariada para **dados qualitativos**: tabelas de contingência, **Teste Qui-Quadrado ($\chi^2$)**, cálculo de inércia total e **Análise de Correspondência Simples (CA)** com `prince` | `pandas` `numpy` `scipy` `prince` `matplotlib` `seaborn` |

---

## Como Executar

```bash
pip install pandas numpy scipy matplotlib seaborn plotly prince jupyter
jupyter notebook
```
