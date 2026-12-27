# -*- coding: utf-8 -*-
# ============================================================================
#  AULA 5 - LIMITES E DERIVADAS PARA CIENCIA DE DADOS
#  Temas dos PDFs: Limites, Derivadas, Derivadas parciais e gradiente
#
#  EXEMPLO UNICO (usado em TODA a aula): "Mercado do Vitor", um supermercado.
#  A ideia e: LIMITE = "para onde o valor tende a ir"; DERIVADA = "velocidade
#  da mudanca"; GRADIENTE = "para que lado mexer os precos para ganhar mais".
# ============================================================================

import numpy as np  # NumPy: ajuda a fazer contas com listas de numeros de uma vez

print("====== AULA 5 - LIMITES E DERIVADAS NO MERCADO DO VITOR ======\n")  # Titulo


# ----------------------------------------------------------------------------
# DADOS DO NOSSO EXEMPLO (reaproveitados da Aula 4)
# ----------------------------------------------------------------------------
custo_fixo_mensal = 2000.0        # Gasto que nao muda no mes: aluguel, luz, salarios (R$)
custo_por_caixa_de_leite = 3.00   # Quanto o mercado paga por caixa de leite ao fornecedor (R$)

print("Custo fixo do mes.......:", custo_fixo_mensal, "R$")        # Mostra o custo fixo
print("Custo de cada caixa.....:", custo_por_caixa_de_leite, "R$\n")# Mostra o custo por caixa


# ----------------------------------------------------------------------------
# 1) LIMITES  (PDF 1-Limites)
#    Limite e "o valor para onde a conta se aproxima" quando x fica bem grande
#    (ou perto de um ponto). Aqui: o CUSTO MEDIO por caixa quando vendo MUITO.
# ----------------------------------------------------------------------------
print("------ 1) LIMITES ------")  # Secao

# Custo medio por caixa = custo total dividido pela quantidade.
# Custo total = custo fixo + custo por caixa x quantidade.
def custo_medio_por_caixa(quantidade_de_caixas):                  # Custo medio de 1 caixa
    custo_total = custo_fixo_mensal + custo_por_caixa_de_leite * quantidade_de_caixas  # Total gasto
    custo_medio = custo_total / quantidade_de_caixas              # Divide pelo numero de caixas
    return custo_medio                                          # Devolve o custo medio

# Quanto mais caixas vendo, mais o custo fixo se "dilui" e o medio se aproxima do custo por caixa.
for quantidade_de_teste in [10, 100, 1000, 100000]:              # Quantidades cada vez maiores
    print("Vendendo", quantidade_de_teste, "caixas, custo medio por caixa:",
          round(custo_medio_por_caixa(quantidade_de_teste), 4), "R$")  # Mostra o custo medio

# O limite: com a quantidade tendendo ao infinito, o custo medio TENDE ao custo por caixa.
print("Limite (vendendo quantidade quase infinita) tende a:",
      custo_por_caixa_de_leite, "R$ por caixa")                   # Valor para onde tudo caminha
print("Negocio: vender mais dilui o custo fixo; o custo medio nunca fica abaixo do custo por caixa.\n")


# ----------------------------------------------------------------------------
# 2) DERIVADAS  (PDF 2-Derivadas)
#    Derivada e a "velocidade da mudanca": quanto o resultado muda quando a
#    entrada aumenta UM pouquinho. No negocio: o LUCRO EXTRA de vender mais 1.
# ----------------------------------------------------------------------------
print("------ 2) DERIVADAS ------")  # Secao

# Reaproveitamos a funcao de lucro da Aula 4: lucro = -40*preco^2 + 520*preco - 1200.
def lucro_pelo_preco(preco):                                      # Lucro em funcao do preco
    lucro = -40 * (preco ** 2) + 520 * preco - 1200              # Formula do lucro (parabola)
    return lucro                                                # Devolve o lucro

# A derivada pela DEFINICAO: medir a mudanca usando um passo bem pequeno.
def derivada_do_lucro(preco):                                     # Velocidade de mudanca do lucro
    passo_bem_pequeno = 0.0001                                   # Avanca so um tiquinho no preco
    lucro_depois = lucro_pelo_preco(preco + passo_bem_pequeno)   # Lucro logo apos o preco
    lucro_agora = lucro_pelo_preco(preco)                        # Lucro no preco atual
    variacao = (lucro_depois - lucro_agora) / passo_bem_pequeno  # Mudanca dividida pelo passo
    return variacao                                             # Devolve a inclinacao (derivada)

# A derivada positiva = ainda vale a pena subir o preco; negativa = ja passou do ponto.
for preco_de_teste in [4.0, 5.0, 6.5, 8.0]:                       # Alguns precos para testar
    inclinacao = derivada_do_lucro(preco_de_teste)               # Calcula a derivada ali
    print("No preco R$", preco_de_teste, "a derivada do lucro e:", round(inclinacao, 2),
          "(positiva = subir preco ainda ajuda; negativa = ja passou do ideal)")

# Onde a derivada e ZERO esta o topo da parabola (o lucro maximo).
# Pela formula (derivada = -80*preco + 520 = 0) -> preco = 520 / 80.
preco_de_lucro_maximo = 520 / 80                                  # Preco em que a derivada zera
print("\nPreco de lucro maximo (derivada = 0):", preco_de_lucro_maximo, "R$")  # Mostra o preco otimo
print("Derivada nesse preco (deve ser ~0):",
      round(derivada_do_lucro(preco_de_lucro_maximo), 2))         # Confirma que zerou
print("Negocio: a derivada aponta se mexer no preco aumenta ou diminui o lucro.\n")


# ----------------------------------------------------------------------------
# 3) DERIVADAS PARCIAIS E GRADIENTE  (PDF 3-Derivadas parciais e gradiente)
#    Quando o lucro depende de DOIS precos (leite e pao), medimos a mudanca de
#    cada um por vez (derivada parcial). O GRADIENTE junta as duas e aponta o
#    lado que faz o lucro crescer mais rapido.
# ----------------------------------------------------------------------------
print("------ 3) DERIVADAS PARCIAIS E GRADIENTE ------")  # Secao

# Lucro total do mercado depende do preco do leite E do preco do pao.
# Exemplo: lucro = -30*preco_leite^2 + 300*preco_leite - 20*preco_pao^2 + 160*preco_pao.
def lucro_dois_produtos(preco_leite, preco_pao):                  # Lucro dependendo de 2 precos
    parte_do_leite = -30 * (preco_leite ** 2) + 300 * preco_leite # Contribuicao do leite
    parte_do_pao = -20 * (preco_pao ** 2) + 160 * preco_pao       # Contribuicao do pao
    lucro = parte_do_leite + parte_do_pao                        # Soma as duas contribuicoes
    return lucro                                                # Devolve o lucro total

# Vamos olhar o lucro num ponto de partida: leite a R$4 e pao a R$3.
preco_leite_atual = 4.0   # Preco do leite que estamos praticando hoje (R$)
preco_pao_atual = 3.0     # Preco do pao que estamos praticando hoje (R$)
print("Lucro no ponto inicial (leite R$4, pao R$3):",
      lucro_dois_produtos(preco_leite_atual, preco_pao_atual), "R$")  # Lucro de partida

# DERIVADA PARCIAL no preco do leite: mexe SO no leite, mantem o pao parado.
passo_bem_pequeno = 0.0001                                        # Tiquinho de mudanca no preco
parcial_no_leite = (
    lucro_dois_produtos(preco_leite_atual + passo_bem_pequeno, preco_pao_atual)  # Mexe so no leite
    - lucro_dois_produtos(preco_leite_atual, preco_pao_atual)                    # Menos o lucro atual
) / passo_bem_pequeno                                             # Dividido pelo passo

# DERIVADA PARCIAL no preco do pao: mexe SO no pao, mantem o leite parado.
parcial_no_pao = (
    lucro_dois_produtos(preco_leite_atual, preco_pao_atual + passo_bem_pequeno)  # Mexe so no pao
    - lucro_dois_produtos(preco_leite_atual, preco_pao_atual)                    # Menos o lucro atual
) / passo_bem_pequeno                                             # Dividido pelo passo

print("Derivada parcial no preco do leite:", round(parcial_no_leite, 2),
      "(quanto o lucro muda ao subir so o leite)")                # Sensibilidade ao leite
print("Derivada parcial no preco do pao..:", round(parcial_no_pao, 2),
      "(quanto o lucro muda ao subir so o pao)")                  # Sensibilidade ao pao

# O GRADIENTE e a dupla (parcial do leite, parcial do pao): aponta a direcao de subida.
gradiente = np.array([parcial_no_leite, parcial_no_pao])          # Junta as duas parciais
print("Gradiente (leite, pao):", np.round(gradiente, 2))          # Mostra o vetor gradiente
print("Negocio: o gradiente diz para que lado ajustar cada preco para o lucro crescer mais rapido.")

# Onde as duas parciais sao ZERO esta o melhor par de precos (lucro maximo).
# Pelas formulas: leite -> -60*preco + 300 = 0 (preco = 5); pao -> -40*preco + 160 = 0 (preco = 4).
melhor_preco_leite = 300 / 60                                     # Preco do leite que zera a parcial
melhor_preco_pao = 160 / 40                                       # Preco do pao que zera a parcial
print("\nMelhor preco do leite:", melhor_preco_leite, "R$ | melhor preco do pao:",
      melhor_preco_pao, "R$")                                     # Par de precos otimo
print("Lucro maximo com esses precos:",
      lucro_dois_produtos(melhor_preco_leite, melhor_preco_pao), "R$")  # Lucro no ponto otimo

print("\n====== FIM DA AULA 5 ======")  # Encerramento da aula
