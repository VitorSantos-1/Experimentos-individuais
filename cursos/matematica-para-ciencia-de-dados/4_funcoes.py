# -*- coding: utf-8 -*-
# ============================================================================
#  AULA 4 - FUNCOES PARA CIENCIA DE DADOS
#  Temas dos PDFs: Funcoes, Funcao do 1o grau, Funcao do 2o grau,
#                  Polinomios, Raizes
#
#  EXEMPLO UNICO (usado em TODA a aula): "Mercado do Vitor", um supermercado.
#  A ideia e: uma funcao e uma "maquina" que recebe um numero e devolve outro.
#  Aqui ela recebe "quantidade" ou "preco" e devolve "custo", "receita", "lucro".
# ============================================================================

import numpy as np  # NumPy: ajuda a fazer contas com listas de numeros de uma vez

print("====== AULA 4 - FUNCOES NO MERCADO DO VITOR ======\n")  # Titulo da aula


# ----------------------------------------------------------------------------
# DADOS DO NOSSO EXEMPLO (vamos reaproveitar esses numeros o tempo todo)
# ----------------------------------------------------------------------------
custo_fixo_mensal = 2000.0        # Aluguel + luz + salarios: gasto que nao muda no mes (R$)
custo_por_caixa_de_leite = 3.00   # Quanto o mercado paga ao fornecedor por caixa de leite (R$)
preco_de_venda_do_leite = 5.00    # Por quanto o mercado vende cada caixa de leite (R$)

print("Custo fixo do mes.........:", custo_fixo_mensal, "R$")        # Mostra o custo fixo
print("Custo de cada caixa.......:", custo_por_caixa_de_leite, "R$") # Mostra o custo por caixa
print("Preco de venda da caixa...:", preco_de_venda_do_leite, "R$\n")# Mostra o preco de venda


# ----------------------------------------------------------------------------
# 1) FUNCOES  (PDF 1-Funcoes)
#    Uma funcao e uma "maquina": entra um numero, sai outro numero.
#    Aqui: entra a QUANTIDADE de caixas vendidas, sai a RECEITA (dinheiro que entra).
# ----------------------------------------------------------------------------
print("------ 1) FUNCOES ------")  # Secao

# Definimos a funcao receita: recebe a quantidade e devolve o dinheiro que entra.
def receita_do_leite(quantidade_de_caixas):                       # "def" cria a maquina (funcao)
    dinheiro_que_entra = preco_de_venda_do_leite * quantidade_de_caixas  # preco x quantidade
    return dinheiro_que_entra                                     # Devolve o resultado

# Usamos a funcao com 3 quantidades diferentes para ver o que ela devolve.
print("Vendendo 10 caixas, entra:", receita_do_leite(10), "R$")   # Chama a maquina com 10
print("Vendendo 50 caixas, entra:", receita_do_leite(50), "R$")   # Chama a maquina com 50
print("Vendendo 200 caixas, entra:", receita_do_leite(200), "R$") # Chama a maquina com 200

# O que isso diz para o negocio: a mesma regra serve para qualquer quantidade.
print("Negocio: uma funcao guarda a REGRA; mudo so a entrada e ja tenho a resposta.\n")


# ----------------------------------------------------------------------------
# 2) FUNCAO DO 1o GRAU  (PDF 2-Funcao do 1o grau)
#    E uma linha reta: resultado = (valor_por_unidade * x) + valor_inicial.
#    Aqui: o CUSTO TOTAL cresce de forma reta conforme vendemos mais caixas.
# ----------------------------------------------------------------------------
print("------ 2) FUNCAO DO 1o GRAU (linha reta) ------")  # Secao

# Custo total = custo fixo (comeco) + custo por caixa (inclinacao) x quantidade.
def custo_total_do_leite(quantidade_de_caixas):                   # Funcao do custo total
    custo_que_varia = custo_por_caixa_de_leite * quantidade_de_caixas  # Parte que cresce com a venda
    custo_total = custo_fixo_mensal + custo_que_varia             # Soma o fixo com o que varia
    return custo_total                                           # Devolve o custo total

# O "valor inicial" (quando a quantidade e zero) e o proprio custo fixo.
print("Custo com 0 caixa (valor inicial):", custo_total_do_leite(0), "R$")    # So o custo fixo
print("Custo com 100 caixas.............:", custo_total_do_leite(100), "R$")  # Fixo + 100 caixas
print("Custo com 300 caixas.............:", custo_total_do_leite(300), "R$")  # Fixo + 300 caixas

# A "inclinacao" e quanto o custo sobe a cada 1 caixa a mais (o custo por caixa).
print("Inclinacao (sobe por caixa):", custo_por_caixa_de_leite, "R$ a cada caixa a mais")
print("Negocio: funcao do 1o grau modela custo que cresce num ritmo constante.\n")


# ----------------------------------------------------------------------------
# 3) FUNCAO DO 2o GRAU  (PDF 3-Funcao do 2o grau)
#    Tem o formato de uma parabola (um "U" ou um "U de cabeca para baixo").
#    Aqui: se subo muito o preco, vendo menos. Existe um preco que da LUCRO MAXIMO.
# ----------------------------------------------------------------------------
print("------ 3) FUNCAO DO 2o GRAU (parabola) ------")  # Secao

# Regra simples de mercado: quanto maior o preco, menos caixas as pessoas compram.
# Suponha: quantidade_vendida = 400 - 40 * preco  (cada R$1 a mais tira 40 vendas).
def quantidade_vendida_pelo_preco(preco):                         # Quanto vende para cada preco
    quantidade = 400 - 40 * preco                                 # Demanda cai quando o preco sobe
    return quantidade                                            # Devolve a quantidade estimada

# Lucro = (preco - custo por caixa) x quantidade vendida.
# Ao abrir essa conta, aparece o "preco ao quadrado" -> vira funcao do 2o grau.
def lucro_pelo_preco(preco):                                      # Lucro em funcao do preco
    quantidade = quantidade_vendida_pelo_preco(preco)             # Quanto vende nesse preco
    lucro_por_caixa = preco - custo_por_caixa_de_leite            # Ganho em cada caixa
    lucro_total = lucro_por_caixa * quantidade                    # Ganho por caixa x quantidade
    return lucro_total                                           # Devolve o lucro total

# Testamos varios precos para enxergar a parabola (o lucro sobe e depois cai).
for preco_de_teste in [3.0, 4.0, 5.0, 6.0, 7.0, 8.0]:            # Varre precos de R$3 a R$8
    print("Preco R$", preco_de_teste,
          "-> vende", quantidade_vendida_pelo_preco(preco_de_teste), "caixas",
          "| lucro R$", round(lucro_pelo_preco(preco_de_teste), 2))  # Mostra venda e lucro

# O ponto mais alto da parabola (o "vertice") e o preco de lucro maximo.
# Formula do vertice: preco_otimo = -b / (2a). Vamos descobrir a e b.
# Abrindo a conta do lucro: lucro = -40*preco^2 + 520*preco - 1200.
coeficiente_a = -40        # Numero que acompanha o preco ao quadrado (abre para baixo)
coeficiente_b = 520        # Numero que acompanha o preco
preco_otimo = -coeficiente_b / (2 * coeficiente_a)                # Formula do vertice
print("\nPreco que da o MAIOR lucro:", preco_otimo, "R$")         # Mostra o preco otimo
print("Lucro nesse preco:", round(lucro_pelo_preco(preco_otimo), 2), "R$")  # Lucro maximo
print("Negocio: a parabola mostra que existe um preco ideal, nem baixo nem alto demais.\n")


# ----------------------------------------------------------------------------
# 4) POLINOMIOS  (PDF 4-Polinomios)
#    Um polinomio e uma soma de termos com potencias (x, x^2, x^3...).
#    Serve para modelar curvas mais "livres", como uma projecao de vendas.
# ----------------------------------------------------------------------------
print("------ 4) POLINOMIOS ------")  # Secao

# Projecao das vendas ao longo dos meses (1 a 12) com um polinomio do 3o grau.
# vendas(mes) = 2*mes^3 - 30*mes^2 + 100*mes + 500  (so um exemplo de curva).
def vendas_projetadas(mes):                                       # Vendas estimadas para um mes
    termo_do_cubo = 2 * (mes ** 3)                                # Parte com mes elevado a 3
    termo_do_quadrado = -30 * (mes ** 2)                          # Parte com mes elevado a 2
    termo_simples = 100 * mes                                     # Parte com mes elevado a 1
    valor_inicial = 500                                          # Parte sem mes (constante)
    vendas = termo_do_cubo + termo_do_quadrado + termo_simples + valor_inicial  # Soma tudo
    return vendas                                               # Devolve as vendas do mes

# Mostramos a projecao de alguns meses para ver a curva subir e descer.
for mes_de_teste in [1, 3, 6, 9, 12]:                             # Alguns meses do ano
    print("Mes", mes_de_teste, "-> vendas projetadas:",
          vendas_projetadas(mes_de_teste), "unidades")            # Mostra a projecao

# Dica: NumPy tambem avalia polinomios de uma vez usando os coeficientes.
coeficientes_do_polinomio = [2, -30, 100, 500]                    # Mesmos numeros, do maior grau ao menor
print("Mesma conta para o mes 6 via NumPy:",
      int(np.polyval(coeficientes_do_polinomio, 6)), "unidades")  # Confere o resultado do mes 6
print("Negocio: polinomios modelam tendencias que sobem e descem ao longo do tempo.\n")


# ----------------------------------------------------------------------------
# 5) RAIZES  (PDF 5-Raizes)
#    Raiz de uma funcao e o valor de x que faz o resultado ser ZERO.
#    No negocio: e o PONTO DE EQUILIBRIO, onde o lucro e exatamente zero.
# ----------------------------------------------------------------------------
print("------ 5) RAIZES (ponto de equilibrio) ------")  # Secao

# Usamos a funcao de lucro do item 3: lucro = -40*preco^2 + 520*preco - 1200.
# As raizes sao os precos em que o lucro vira ZERO (nem ganha nem perde).
coeficientes_do_lucro = [-40, 520, -1200]                         # a, b, c da funcao do lucro
raizes_do_lucro = np.roots(coeficientes_do_lucro)                 # NumPy acha os precos de lucro zero
raizes_ordenadas = np.sort(raizes_do_lucro)                       # Coloca da menor para a maior

print("Precos em que o lucro e zero (equilibrio):")               # Explica o que vem
print("  Preco minimo para nao ter prejuizo:", round(raizes_ordenadas[0], 2), "R$")  # Raiz menor
print("  Preco maximo antes de dar prejuizo:", round(raizes_ordenadas[1], 2), "R$")  # Raiz maior

# Confirmando: nessas raizes o lucro realmente fica perto de zero.
print("Conferindo o lucro na raiz menor:",
      round(lucro_pelo_preco(raizes_ordenadas[0]), 2), "R$")      # Deve dar ~0
print("Negocio: entre essas duas raizes o mercado tem lucro; fora delas, prejuizo.")

print("\n====== FIM DA AULA 4 ======")  # Encerramento da aula
