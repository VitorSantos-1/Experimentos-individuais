# Análise Exploratória de Dados (EDA)

Conjunto de **5 notebooks práticos** cobrindo técnicas essenciais de inspeção, higienização, análise univariada/multivariada e estatística para variáveis quantitativas e qualitativas.

---

## Notebooks do Módulo

| Notebook | Células | Objetivo & Técnicas Aplicadas | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `01_estatistica_descritiva_iris.ipynb` | 3 | Exploração descritiva clássica e visualização comparativa sobre o dataset Iris | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |
| `02_analise_precos_combustiveis.ipynb` | 15 | Auditoria de qualidade e análise de mercado regional respondendo a perguntas objetivas: remoção de duplicados, faixa de preço por município, variabilidade por bandeira e identificação de outliers em boxplots | `pandas` `numpy` `matplotlib` `seaborn` `plotly` |
| `03_limpeza_dados_filmes_series.ipynb` | 26 | Fluxo completo de pré-processamento: carregamento, diagnóstico de nulos/tipos (`info`, `describe`), tratamento de inconsistências e visualizações exploratórias | `pandas` `numpy` `matplotlib` `seaborn` |
| `04_analise_exploratoria_funcionarios.ipynb` | 14 | Análise univariada de perfil organizacional com estatísticas descritivas, histogramas e estimativa de densidade (**KDE**) | `pandas` `numpy` `matplotlib` `seaborn` `io` |
| `05_analise_de_correspondencia.ipynb` | 14 | Análise multivariada para **dados qualitativos**: tabelas de contingência, **Teste Qui-Quadrado ($\chi^2$)**, cálculo de inércia e **Análise de Correspondência Simples (CA)** | `pandas` `numpy` `scipy` `prince` `matplotlib` `seaborn` |

---

## Como Executar

```bash
pip install pandas numpy scipy matplotlib seaborn plotly prince jupyter
jupyter notebook
```
