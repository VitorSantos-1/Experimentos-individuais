# -*- coding: utf-8 -*-
# ============================================================================
#  AULA 3 - VETORES E MATRIZES PARA CIENCIA DE DADOS
#  Temas: Sistema de coordenadas, Operacoes com vetores,
#         Distancias no plano, Matrizes, Determinantes
#
#  EXEMPLO UNICO: "Mercado do Vitor". Cada cliente vira um PONTO
#  descrito por (gasto mensal, visitas por mes). Produtos viram uma TABELA.
# ============================================================================

import numpy as np  # NumPy: biblioteca que trabalha com vetores e matrizes

print("====== AULA 3 - VETORES E MATRIZES NO MERCADO DO VITOR ======\n")  # Titulo


# ----------------------------------------------------------------------------
# 1) SISTEMA DE COORDENADAS  (PDF 1-Sistema de coordenadas)
#    Um ponto (x, y) marca um lugar. Usamos para "desenhar" um cliente:
#    eixo X = gasto mensal (R$), eixo Y = numero de visitas no mes.
# ----------------------------------------------------------------------------
print("------ 1) SISTEMA DE COORDENADAS ------")  # Secao

cliente_ana = (300, 8)    # Ana: gasta R$300 por mes e visita 8 vezes
cliente_bruno = (50, 2)   # Bruno: gasta R$50 por mes e visita 2 vezes

print("Cliente Ana  -> gasto:", cliente_ana[0], "R$ | visitas:", cliente_ana[1])     # Ponto da Ana
print("Cliente Bruno-> gasto:", cliente_bruno[0], "R$ | visitas:", cliente_bruno[1]) # Ponto do Bruno
print("Negocio: cada cliente vira um ponto; assim conseguimos agrupar perfis.\n")  # Interpreta


# ----------------------------------------------------------------------------
# 2) OPERACOES COM VETORES  (PDF 2-Operacoes com vetores)
#    Um vetor e uma lista de numeros. Aqui: vendas de 3 produtos.
# ----------------------------------------------------------------------------
print("------ 2) OPERACOES COM VETORES ------")  # Secao

# Vetor = vendas [arroz, feijao, leite] em duas semanas diferentes.
vendas_semana_1 = np.array([120, 80, 200])  # Semana 1: arroz, feijao, leite
vendas_semana_2 = np.array([100, 90, 180])  # Semana 2: arroz, feijao, leite

print("Vendas semana 1:", vendas_semana_1)  # Mostra vetor 1
print("Vendas semana 2:", vendas_semana_2)  # Mostra vetor 2

# SOMA de vetores: soma item a item (total das duas semanas por produto).
vendas_totais = vendas_semana_1 + vendas_semana_2  # [120+100, 80+90, 200+180]
print("Soma (total por produto):", vendas_totais)  # Total das duas semanas

# MULTIPLICACAO por escalar: multiplicar o vetor inteiro por um numero.
# Ex.: projetar o dobro das vendas da semana 1.
projecao_dobro = vendas_semana_1 * 2  # Cada venda vezes 2
print("Semana 1 vezes 2 (projecao):", projecao_dobro)  # Vetor dobrado

# PRODUTO ESCALAR (dot): multiplica item a item e SOMA tudo.
# Usamos para calcular o FATURAMENTO: (quantidades) . (precos).
precos = np.array([5.00, 7.00, 4.50])  # Preco do arroz, feijao, leite (R$)
faturamento_semana_1 = np.dot(vendas_semana_1, precos)  # 120*5 + 80*7 + 200*4,5
print("Precos (R$):", precos)                            # Mostra precos
print("Faturamento semana 1 (produto escalar):", f"R$ {faturamento_semana_1:.2f}")  # Faturamento
print("Negocio: o produto escalar transforma quantidade+preco em dinheiro.\n")  # Interpreta


# ----------------------------------------------------------------------------
# 3) DISTANCIAS NO PLANO  (PDF 3-Distancias no plano cartesiano)
#    Distancia mede quao PARECIDOS sao dois clientes.
#    Perto = perfil parecido. Base de recomendacao e de agrupamento (clustering).
# ----------------------------------------------------------------------------
print("------ 3) DISTANCIAS NO PLANO ------")  # Secao

ponto_ana = np.array(cliente_ana)      # Ana como vetor [300, 8]
ponto_bruno = np.array(cliente_bruno)  # Bruno como vetor [50, 2]

# Distancia euclidiana = raiz da soma dos quadrados das diferencas.
# Passo 1: diferenca em cada eixo (gasto e visitas).
diferenca = ponto_ana - ponto_bruno  # [300-50, 8-2] = [250, 6]

# Passo 2: elevar ao quadrado, somar e tirar a raiz (teorema de Pitagoras).
distancia_ana_bruno = np.sqrt(np.sum(diferenca ** 2))  # raiz( 250^2 + 6^2 )

print("Diferenca (gasto, visitas):", diferenca)                 # Mostra diferencas
print("Distancia entre Ana e Bruno:", round(distancia_ana_bruno, 2))  # Mostra distancia
print("Negocio: clientes proximos tem perfil parecido e recebem ofertas iguais.\n")  # Interpreta


# ----------------------------------------------------------------------------
# 4) MATRIZES  (PDF 4-Matrizes)
#    Matriz = tabela de numeros (linhas x colunas).
#    Aqui: linhas = produtos, colunas = meses. E a cara de uma planilha!
# ----------------------------------------------------------------------------
print("------ 4) MATRIZES ------")  # Secao

# Cada LINHA e um produto; cada COLUNA e um mes (Jan, Fev, Mar).
vendas_por_mes = np.array([
    [120, 130, 125],   # Linha 0 = Arroz  (jan, fev, mar)
    [80,   85,  90],   # Linha 1 = Feijao (jan, fev, mar)
    [200, 190, 210],   # Linha 2 = Leite  (jan, fev, mar)
])

print("Matriz de vendas (linhas=produtos, colunas=meses):")  # Legenda
print(vendas_por_mes)                                         # Mostra a tabela

# Somar cada LINHA (axis=1) = total de cada produto no trimestre.
total_por_produto = vendas_por_mes.sum(axis=1)  # Soma ao longo das colunas
print("Total por produto (trimestre):", total_por_produto)  # Arroz, Feijao, Leite

# Somar cada COLUNA (axis=0) = total vendido em cada mes.
total_por_mes = vendas_por_mes.sum(axis=0)  # Soma ao longo das linhas
print("Total por mes (jan, fev, mar):", total_por_mes)  # Totais mensais

# MULTIPLICACAO de matriz por vetor de precos = faturamento por mes.
precos_dos_produtos = np.array([5.00, 7.00, 4.50])  # Preco de arroz, feijao, leite
# Precisamos (meses x produtos) . (produtos) -> transpomos a matriz com .T
faturamento_por_mes = vendas_por_mes.T @ precos_dos_produtos  # @ e multiplicacao de matriz
print("Faturamento por mes (jan, fev, mar):",
      np.round(faturamento_por_mes, 2))  # Dinheiro em cada mes
print("Negocio: uma matriz guarda a planilha inteira e calcula tudo de uma vez.\n")  # Interpreta


# ----------------------------------------------------------------------------
# 5) DETERMINANTES  (PDF 5-Determinantes)
#    O determinante e um numero que resume uma matriz quadrada.
#    Se for ZERO, o sistema nao tem solucao unica. Serve para RESOLVER SISTEMAS.
# ----------------------------------------------------------------------------
print("------ 5) DETERMINANTES ------")  # Secao

# Problema real: dois combos vendidos, quero achar o preco de arroz e feijao.
# Combo 1: 2 arroz + 1 feijao custou R$17.  -> 2a + 1b = 17
# Combo 2: 1 arroz + 3 feijao custou R$26.  -> 1a + 3b = 26
matriz_dos_combos = np.array([
    [2, 1],   # Coeficientes do combo 1 (2 arroz, 1 feijao)
    [1, 3],   # Coeficientes do combo 2 (1 arroz, 3 feijao)
])
precos_totais_dos_combos = np.array([17, 26])  # Quanto cada combo custou (R$)

# O determinante nos diz se da para resolver (precisa ser diferente de zero).
determinante = np.linalg.det(matriz_dos_combos)  # Calcula o determinante
print("Determinante da matriz:", round(determinante, 2))  # Mostra o determinante

# Como o determinante nao e zero, existe UMA solucao. Vamos achar os precos.
precos_encontrados = np.linalg.solve(matriz_dos_combos, precos_totais_dos_combos)  # Resolve o sistema
print("Preco do arroz (R$):", round(precos_encontrados[0], 2))   # Preco do arroz
print("Preco do feijao (R$):", round(precos_encontrados[1], 2))  # Preco do feijao
print("Negocio: com o determinante diferente de zero, descobrimos os precos exatos.")  # Interpreta

print("\n====== FIM DA AULA 3 ======")  # Encerramento
