# Machine Learning & Deep Learning

Trilha progressiva de **7 notebooks práticos** cobrindo desde inferência bayesiana e algoritmos clássicos de aprendizado supervisionado/não supervisionado até a implementação de uma **rede neural do zero em NumPy** e arquiteturas profundas (**MLP, CNN e RNN**) em **TensorFlow/Keras** e **PyTorch**.

---

## Evolução dos Experimentos

| # | Notebook | Células | Foco Técnico & Algoritmos | Bibliotecas |
| :-: | :--- | :---: | :--- | :--- |
| 01 | `01_fundamentos_estatisticos_e_modelos_lineares.ipynb` | 39 | Teorema de Bayes (conhecimento a priori/posteriori), modelos paramétricos vs. não-paramétricos e modelagem linear | `numpy` `pandas` `scipy` `statsmodels` `matplotlib` |
| 02 | `02_agrupamento_kmeans_clientes.ipynb` | 11 | Clusterização não supervisionada de clientes com **K-Means** e visualização interativa dos segmentos | `sklearn` `pandas` `numpy` `plotly` `seaborn` |
| 03 | `03_classificacao_naive_bayes_e_regressao_logistica.ipynb` | 12 | Comparativo de classificação binária/multiclasse entre **Naive Bayes** e **Regressão Logística** com métricas visuais | `sklearn` `pandas` `matplotlib` `seaborn` |
| 04 | `04_metodos_avancados_e_reducao_dimensionalidade.ipynb` | 11 | Transformações lineares e redução de dimensionalidade com **PCA (Análise de Componentes Principais)** e **SVD** | `sklearn` `pandas` `numpy` `matplotlib` |
| 05 | `05_rede_neural_xor_numpy.ipynb` | 30 | Implementação matemática **from scratch** (apenas `NumPy`) de uma Rede Neural para resolver o problema não-linear **XOR**, incluindo função de ativação, derivada e retropropagação | `numpy` `matplotlib` |
| 06 | `06_rede_neural_keras_diabetes.ipynb` | 7 | Rede neural densa em **Keras/TensorFlow** aplicada à predição de diabetes (`banco/pima-dataset1.csv`) | `tensorflow` `keras` `numpy` |
| 07 | `07_implementacao_redes_neurais_mlp_cnn_rnn.ipynb` | 24 | Implementação comparativa de três arquiteturas fundamentais — **MLP**, **CNN** e **RNN** — lado a lado em **TensorFlow** e **PyTorch** | `tensorflow` `torch` `numpy` |

---

## Como Executar

```bash
pip install numpy pandas scipy statsmodels scikit-learn matplotlib seaborn plotly tensorflow torch jupyter
jupyter notebook
```
