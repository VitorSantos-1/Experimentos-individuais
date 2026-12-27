# Matemática para Ciência de Dados

Coletânea de **5 scripts Python comentados passo a passo** que traduzem os pilares matemáticos da Ciência de Dados e do Machine Learning para a intuição prática de negócio e código executável.

---

## Visão Geral & Abordagem Pedagógica

Muitos profissionais encontram barreira na matemática para Ciência de Dados porque ela costuma ser ensinada de forma abstrata e desconectada do código. Cada script deste módulo adota o princípio *"um número, uma conta e o que ela significa para o negócio"*, conectando diretamente conceitos matemáticos a problemas reais de **métricas comerciais, filtragem SQL, álgebra de features e otimização de modelos**.

---

## Scripts do Módulo

| Arquivo | Linhas | Tema Central | Conexão Direta com Dados, BI & ML |
| :--- | :---: | :--- | :--- |
| `1_aritmetica.py` | 154 | Aritmética aplicada, potências, raízes, razão/proporção e logaritmos (`math`) | Variação percentual (YoY/MoM), juros/projeções, escalas logarítmicas para normalização de dados assimétricos |
| `2_conjuntos_e_logica.py` | 115 | Teoria dos conjuntos (união, interseção, diferença, subconjuntos) e lógica booleana | Filtros de segmentação de clientes, regras de negócio e equivalência direta com `INNER/LEFT/EXCEPT JOIN` em SQL |
| `3_vetores_e_matrizes.py` | 144 | Álgebra linear introdutória: vetores, operações elemento a elemento, produto escalar e matrizes | Representação de linhas e features em DataFrames, similaridade entre perfis e transformações lineares |
| `4_funcoes.py` | 162 | Funções lineares, quadráticas, exponenciais, domínio/imagem e composição | Modelagem de relações entre preço/demanda, curvas de custo e funções de ativação em redes neurais |
| `5_limites_e_derivadas.py` | 140 | Noção intuitiva e numérica de limites, taxas de variação instantânea e derivadas | Base matemática do **Gradiente Descendente** para minimizar funções de erro durante o treinamento de modelos de ML |

---

## Como Executar

Todos os scripts utilizam exclusivamente a biblioteca padrão do Python (`math`), podendo ser executados imediatamente em qualquer ambiente:

```bash
python 1_aritmetica.py
python 2_conjuntos_e_logica.py
python 3_vetores_e_matrizes.py
python 4_funcoes.py
python 5_limites_e_derivadas.py
```
