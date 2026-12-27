# -*- coding: utf-8 -*-
# ============================================================================
#  AULA 2 - CONJUNTOS E LOGICA PARA CIENCIA DE DADOS
#  Temas: Conjuntos numericos, Operacoes com conjuntos,
#         Logica proposicional, Tabelas verdade
#
#  EXEMPLO UNICO: "Mercado do Vitor". Agora olhamos para os CLIENTES e as
#  REGRAS de negocio do mercado (promocao, frete, cliente VIP).
# ============================================================================

print("====== AULA 2 - CONJUNTOS E LOGICA NO MERCADO DO VITOR ======\n")  # Titulo


# ----------------------------------------------------------------------------
# 1) CONJUNTOS NUMERICOS  (PDF 1-Conjuntos numericos)
#    Numeros vem em "familias": Naturais, Inteiros, Racionais, Reais.
#    Cada dado do mercado pertence a uma dessas familias.
# ----------------------------------------------------------------------------
print("------ 1) CONJUNTOS NUMERICOS ------")  # Secao

quantidade_em_estoque = 35        # NATURAL: so conta coisas inteiras e positivas (0,1,2...)
saldo_de_caixa = -150             # INTEIRO: pode ser negativo (o caixa ficou no vermelho)
preco_do_pao = 0.75               # RACIONAL: numero com casas decimais (fracao exata)
media_de_clientes_por_dia = 128.4 # REAL: qualquer valor medido na reta dos numeros

print("Estoque (Natural, so inteiro positivo):", quantidade_em_estoque)       # Mostra natural
print("Saldo de caixa (Inteiro, aceita negativo):", saldo_de_caixa)           # Mostra inteiro
print("Preco do pao (Racional, tem decimais):", preco_do_pao)                 # Mostra racional
print("Media de clientes/dia (Real, valor medido):", media_de_clientes_por_dia)  # Mostra real

# Dica de negocio: saber a "familia" evita erro, tipo vender "meio cliente".
print("Negocio: escolher o tipo certo de numero evita dados invalidos.\n")


# ----------------------------------------------------------------------------
# 2) OPERACOES COM CONJUNTOS  (PDF 2-Operacoes com conjuntos)
#    Um conjunto e uma "sacola" de itens sem repeticao.
#    Vamos comparar quem comprou ARROZ e quem comprou FEIJAO.
# ----------------------------------------------------------------------------
print("------ 2) OPERACOES COM CONJUNTOS ------")  # Secao

# set = conjunto em Python (nao aceita item repetido).
clientes_que_compraram_arroz = {"Ana", "Bruno", "Carla", "Daniel"}   # Sacola do arroz
clientes_que_compraram_feijao = {"Carla", "Daniel", "Eva", "Fabio"}  # Sacola do feijao

print("Compraram arroz :", clientes_que_compraram_arroz)   # Mostra sacola 1
print("Compraram feijao:", clientes_que_compraram_feijao)  # Mostra sacola 2

# UNIAO (|): todo mundo que comprou arroz OU feijao (junta as duas sacolas).
compraram_arroz_ou_feijao = clientes_que_compraram_arroz | clientes_que_compraram_feijao
print("Uniao (arroz OU feijao):", compraram_arroz_ou_feijao)  # Base total de clientes

# INTERSECAO (&): quem comprou arroz E feijao (esta nas DUAS sacolas).
compraram_arroz_e_feijao = clientes_que_compraram_arroz & clientes_que_compraram_feijao
print("Intersecao (arroz E feijao):", compraram_arroz_e_feijao)  # Clientes dos dois produtos

# DIFERENCA (-): quem comprou arroz MAS NAO feijao.
so_arroz = clientes_que_compraram_arroz - clientes_que_compraram_feijao
print("Diferenca (so arroz, sem feijao):", so_arroz)  # Alvo para oferecer feijao

# Negocio: a intersecao mostra combos; a diferenca mostra oportunidade de venda.
print("Negocio: quem so compra arroz e alvo de promocao de feijao (venda cruzada).\n")


# ----------------------------------------------------------------------------
# 3) LOGICA PROPOSICIONAL  (PDF 3-Logica proposicional)
#    Uma "proposicao" e uma frase que so pode ser VERDADEIRA ou FALSA.
#    Regras de negocio sao proposicoes combinadas com E / OU / NAO.
# ----------------------------------------------------------------------------
print("------ 3) LOGICA PROPOSICIONAL ------")  # Secao

# Situacao de um cliente especifico:
cliente_e_vip = True            # Proposicao A: o cliente e VIP? (Verdadeiro)
valor_da_compra = 150.00        # Quanto o cliente gastou nesta compra (R$)
compra_acima_de_100 = valor_da_compra > 100  # Proposicao B: gastou mais de 100? (True/False)

print("O cliente e VIP? (A):", cliente_e_vip)                 # Mostra proposicao A
print("A compra passou de R$100? (B):", compra_acima_de_100)  # Mostra proposicao B

# Conectivo E (and): so e verdade se AS DUAS forem verdade.
ganha_frete_gratis = cliente_e_vip and compra_acima_de_100  # Regra: VIP E compra alta
print("Regra 'VIP E compra>100' -> frete gratis?:", ganha_frete_gratis)  # Resultado do E

# Conectivo OU (or): e verdade se PELO MENOS UMA for verdade.
ganha_brinde = cliente_e_vip or compra_acima_de_100  # Regra: VIP OU compra alta
print("Regra 'VIP OU compra>100' -> ganha brinde?:", ganha_brinde)  # Resultado do OU

# Conectivo NAO (not): inverte o valor (vira o contrario).
nao_e_vip = not cliente_e_vip  # Se era VIP (True), vira nao-VIP (False)
print("Regra 'NAO e VIP' (cliente comum?):", nao_e_vip)  # Resultado do NAO

print("Negocio: regras de sistema (frete, brinde, bloqueio) sao pura logica.\n")


# ----------------------------------------------------------------------------
# 4) TABELAS VERDADE  (PDF 4-Tabelas verdade)
#    A tabela verdade lista TODOS os casos possiveis de uma regra,
#    para a gente garantir que ela funciona sempre.
# ----------------------------------------------------------------------------
print("------ 4) TABELA VERDADE ------")  # Secao

# Vamos testar a regra de frete gratis: "VIP E compra>100".
# So existem 4 combinacoes possiveis de (VIP?, compra>100?).
print("VIP?  | Compra>100? | Frete gratis? (VIP E compra>100)")  # Cabecalho da tabela
print("-" * 55)  # Linha separadora (traco repetido 55 vezes)

# Percorremos todas as combinacoes de Verdadeiro/Falso para as duas proposicoes.
for e_vip in [True, False]:                 # Primeiro valor: cliente e VIP ou nao
    for compra_alta in [True, False]:       # Segundo valor: compra passou de 100 ou nao
        resultado_frete = e_vip and compra_alta  # Aplica a regra (E logico)
        # Mostra a linha da tabela, alinhando as colunas:
        print(f"{str(e_vip):5} | {str(compra_alta):11} | {resultado_frete}")

print("\nNegocio: a tabela prova que so o cliente VIP com compra alta paga frete zero.")  # Conclusao
print("\n====== FIM DA AULA 2 ======")  # Encerramento
