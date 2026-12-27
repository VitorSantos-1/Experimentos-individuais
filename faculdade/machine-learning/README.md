# Machine Learning & Deep Learning — Do Bayesiano ao PyTorch

Trilha progressiva de **7 notebooks práticos** cobrindo toda a escada do aprendizado de máquina: inferência bayesiana, clusterização não supervisionada, classificação clássica, redução de dimensionalidade (**PCA e SVD**), implementação matemática de uma **rede neural do zero em NumPy** e arquiteturas profundas (**MLP, CNN e RNN**) comparadas em **TensorFlow/Keras** e **PyTorch**.

---

## Visão Geral

Em vez de tratar modelos como "caixas-pretas", este módulo constrói o entendimento de baixo para cima: primeiro a estatística e o Teorema de Bayes; depois modelos lineares, clusterização e projeções matriciais; em seguida a matemática da retropropagação escrita manualmente com `NumPy` (problema XOR); e, por fim, a implementação em frameworks de produção (**TensorFlow** e **PyTorch**).

---

## Evolução dos Experimentos

| # | Notebook | Células | Foco Técnico, Algoritmos & Conceitos | Bibliotecas |
| :-: | :--- | :---: | :--- | :--- |
| 01 | `01_fundamentos_estatisticos_e_modelos_lineares.ipynb` | 39 | **Teorema de Bayes** (conhecimento *a priori* e atualização *a posteriori*), modelos paramétricos vs. não-paramétricos e regressão linear | `numpy` `pandas` `scipy` `statsmodels` `matplotlib` |
| 02 | `02_agrupamento_kmeans_clientes.ipynb` | 11 | Clusterização não supervisionada de clientes com **K-Means** e visualização interativa dos perfis segmentados | `sklearn` `pandas` `numpy` `plotly` `seaborn` |
| 03 | `03_classificacao_naive_bayes_e_regressao_logistica.ipynb` | 12 | Comparativo de classificação supervisionada entre **Naive Bayes** e **Regressão Logística** com função auxiliar de avaliação | `sklearn` `pandas` `matplotlib` `seaborn` |
| 04 | `04_metodos_avancados_e_reducao_dimensionalidade.ipynb` | 11 | Transformações lineares e redução de dimensionalidade com **PCA (Análise de Componentes Principais)** e **SVD (Decomposição em Valores Singulares)** | `sklearn` `pandas` `numpy` `matplotlib` |
| 05 | `05_rede_neural_xor_numpy.ipynb` | 30 | Implementação **from scratch** (apenas `NumPy`) de uma Rede Neural multicamadas para resolver o problema não-linear **XOR**, codificando função de ativação, derivada, *forward pass* e *backpropagation* | `numpy` `matplotlib` |
| 06 | `06_rede_neural_keras_diabetes.ipynb` | 7 | Rede neural densa em **Keras/TensorFlow** aplicada ao dataset clínico de diabetes (`banco/pima-dataset1.csv`) | `tensorflow` `keras` `numpy` |
| 07 | `07_implementacao_redes_neurais_mlp_cnn_rnn.ipynb` | 24 | Implementação paralela de três arquiteturas fundamentais — **MLP (Perceptron Multicamadas)**, **CNN (Convolucional)** e **RNN (Recorrente)** — em **TensorFlow** e **PyTorch** | `tensorflow` `torch` `numpy` |

---

## Como Executar

```bash
pip install numpy pandas scipy statsmodels scikit-learn matplotlib seaborn plotly tensorflow torch jupyter
jupyter notebook
```
