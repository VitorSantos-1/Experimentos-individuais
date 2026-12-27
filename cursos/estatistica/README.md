# Estatística Aplicada à Ciência de Dados

Trilha completa de **estatística descritiva, teoria da probabilidade e inferência estatística** implementada em Python, unindo rigor conceitual, funções auxiliares reutilizáveis e aplicação prática em estudos de caso.

---

## Visão Geral & Relevância Analítica

No dia a dia de Business Intelligence e Ciência de Dados, olhar apenas para médias aritméticas mascara riscos operacionais e comerciais. Uma média de vendas ou de lead time pode parecer saudável enquanto esconde alta variabilidade, assimetria severa ou outliers que distorcem decisões.

Esta trilha documenta a passagem da **análise descritiva** (resumo e visualização de dados) para a **análise inferencial** (estimar parâmetros populacionais a partir de amostras e validar hipóteses com rigor estatístico).

---

## Notebooks da Trilha

| Notebook | Células | Tópicos & Técnicas Abordadas | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `fundamentos_estatisticos.ipynb` | 278 | Guia extensivo e estruturado: papel da estatística na análise de dados, funções auxiliares de diagnóstico, medidas de tendência central, dispersão, posição relativa, análise exploratória e gráficos interativos | `pandas` `numpy` `math` `matplotlib` `seaborn` `plotly` `sklearn` |
| `distribuições_de_probabilidade.ipynb` | 13 | Experimentos práticos e modelagem de distribuições discretas e contínuas: **Distribuição de Bernoulli**, **Distribuição Binomial** e cálculo probabilístico com `scipy` | `numpy` `pandas` `scipy` `matplotlib` `seaborn` |
| `intervalo_confianca_teste_hipoteses.ipynb` | 52 | Conceito de população vs. **Amostra**, cálculo de **Erro Padrão**, construção de **Intervalos de Confiança** e execução de **Testes de Hipóteses** | `pandas` `numpy` `scipy` `math` `matplotlib` `seaborn` `plotly` `sklearn` |
| `analise_exploratoria_dados_dataset.ipynb` | 20 | Aplicação integrada de estatística descritiva e análise exploratória em um dataset de estudo de caso real | `pandas` `numpy` `matplotlib` `seaborn` `sklearn` |

---

## Pilares Conceituais Trabalhados

1. **Estatística Descritiva:** média, mediana, moda, variância, desvio padrão, quartis, amplitude interquartil (IQR) e detecção de valores extremos.
2. **Probabilidade Aplicada:** espaço amostral, variáveis aleatórias, ensaios de Bernoulli e modelagem Binomial para eventos de sucesso/falha.
3. **Inferência & Tomada de Decisão:** erro padrão da média ($\sigma / \sqrt{n}$), margem de erro, interpretação correta de intervalos de confiança (ex.: 95%) e leitura de p-valor em testes de hipóteses.

---

## Como Executar

```bash
pip install pandas numpy scipy matplotlib seaborn plotly scikit-learn jupyter
jupyter notebook
```
