#   ARITMETICA PARA CIENCIA DE DADOS
#   A ideia e: um numero, uma conta, e o que ela significa para o negocio.

import math  # Biblioteca de matematica padrao do Python (raiz, logaritmo, etc.)

print("====== AULA 1 - ARITMETICA NO MERCADO DO VITOR ======\n")  # Titulo

# ----------------------------------------------------------------------------
# DADOS DO NOSSO EXEMPLO (vamos reaproveitar esses numeros o tempo todo)
# ----------------------------------------------------------------------------
vendas_arroz = 120          # Quantidade de pacotes de arroz vendidos no mes
vendas_feijao = 80          # Quantidade de pacotes de feijao vendidos no mes
vendas_leite = 200          # Quantidade de caixas de leite vendidas no mes
total_de_itens_vendidos = vendas_arroz + vendas_feijao + vendas_leite  # Soma tudo

print("Arroz vendido....:", vendas_arroz, "pacotes")   # Mostra arroz
print("Feijao vendido...:", vendas_feijao, "pacotes")  # Mostra feijao
print("Leite vendido....:", vendas_leite, "caixas")    # Mostra leite
print("Total de itens...:", total_de_itens_vendidos, "produtos\n")  # Mostra total

# ----------------------------------------------------------------------------
# 1) FRACOES  (PDF 1-Fracoes)
#    Uma fracao e "uma parte do todo". Em negocio, e participacao/proporcao.
# ----------------------------------------------------------------------------
print("------ 1) FRACOES ------")  # Secao

# A fracao do leite = quantidade de leite DIVIDIDA pelo total de itens.
fracao_do_leite = vendas_leite / total_de_itens_vendidos  # Parte dividida pelo todo

print("Fracao do leite nas vendas:", vendas_leite, "/", total_de_itens_vendidos,
      "=", round(fracao_do_leite, 4))  # Mostra a fracao arredondada

# O que isso diz para o negocio: de cada 1 item vendido, essa parte foi leite.
print("Negocio: o leite representa", round(fracao_do_leite, 4),
      "do total vendido (quanto mais perto de 1, mais o leite domina as vendas).\n")


# ----------------------------------------------------------------------------
# 2) PORCENTAGEM  (PDF 2-Porcentagem)
#    Porcentagem e so uma fracao multiplicada por 100 (parte "por cem").
# ----------------------------------------------------------------------------
print("------ 2) PORCENTAGEM ------")  # Secao

# Transformar a fracao do leite em porcentagem: multiplica por 100.
porcentagem_do_leite = fracao_do_leite * 100  # Fracao vira "a cada 100"

print("O leite e", round(porcentagem_do_leite, 2), "% de tudo que foi vendido.")  # Mostra %

# --- Desconto: tirar uma porcentagem de um preco ---
preco_do_leite = 5.00                       # Preco cheio de uma caixa de leite (R$)
percentual_de_desconto = 10                 # Vamos dar 10% de desconto na promocao
valor_do_desconto = preco_do_leite * (percentual_de_desconto / 100)  # Quanto cai do preco
preco_com_desconto = preco_do_leite - valor_do_desconto  # Preco final apos o desconto

print("Preco cheio do leite:", f"R$ {preco_do_leite:.2f}")        # Preco original
print("Desconto de", percentual_de_desconto, "% =", f"R$ {valor_do_desconto:.2f}")  # Valor do desconto
print("Preco na promocao:", f"R$ {preco_com_desconto:.2f}")       # Preco promocional

# --- Margem de lucro: quanto sobra em cima do custo, em porcentagem ---
custo_do_leite = 3.50                        # Quanto o mercado paga ao fornecedor (R$)
lucro_por_caixa = preco_do_leite - custo_do_leite  # Lucro em reais por caixa vendida
margem_de_lucro = (lucro_por_caixa / preco_do_leite) * 100  # Lucro como % do preco

print("Lucro por caixa:", f"R$ {lucro_por_caixa:.2f}",
      "-> margem de", round(margem_de_lucro, 2), "%")  # Mostra lucro e margem

# --- Crescimento percentual: comparar este mes com o mes passado ---
faturamento_mes_passado = 10000.00           # Faturamento do mes anterior (R$)
faturamento_deste_mes = 12500.00             # Faturamento do mes atual (R$)
crescimento = ((faturamento_deste_mes - faturamento_mes_passado)
               / faturamento_mes_passado) * 100  # Variacao em % sobre o mes passado

print("Faturamento cresceu", round(crescimento, 2), "% em relacao ao mes passado.\n")  # Mostra crescimento


# ----------------------------------------------------------------------------
# 3) POTENCIACAO  (PDF 3-Potenciacao)
#    Potencia e multiplicar um numero por ele mesmo varias vezes.
#    No negocio, serve para CRESCIMENTO COMPOSTO (juros, crescimento mes a mes).
# ----------------------------------------------------------------------------
print("------ 3) POTENCIACAO ------")  # Secao

base_do_crescimento = 1.05    # 1,05 significa "cresce 5% por mes" (100% + 5%)
quantidade_de_meses = 12      # Vamos projetar 12 meses para frente

# 1,05 elevado a 12 = aplicar 5% de crescimento, 12 vezes seguidas (composto).
fator_de_crescimento = base_do_crescimento ** quantidade_de_meses  # Operador ** = potencia

faturamento_projetado = faturamento_deste_mes * fator_de_crescimento  # Projecao final

print("Crescendo 5% ao mes durante", quantidade_de_meses, "meses:")   # Explica o cenario
print("Fator = 1.05 ^", quantidade_de_meses, "=", round(fator_de_crescimento, 4))  # Mostra a potencia
print("Faturamento projetado:", f"R$ {faturamento_projetado:.2f}")    # Mostra projecao
print("Negocio: potencia mostra o efeito 'bola de neve' do crescimento composto.\n")


# ----------------------------------------------------------------------------
# 4) RADICIACAO  (PDF 4-Radiciacao)
#    Raiz e a operacao INVERSA da potencia: "que numero elevado a N da X?".
#    No negocio, serve para achar a TAXA MEDIA de crescimento.
# ----------------------------------------------------------------------------
print("------ 4) RADICIACAO ------")  # Secao

faturamento_inicial = 10000.00    # Onde comecamos (R$)
faturamento_final = 16000.00      # Onde chegamos depois de um tempo (R$)
numero_de_periodos = 4            # Em quantos periodos (ex.: 4 anos)

# Quanto o faturamento multiplicou no total (ex.: 1,6 = cresceu 60% somando tudo).
multiplicacao_total = faturamento_final / faturamento_inicial  # Razao fim/inicio

# A raiz de indice N "distribui" esse crescimento igualmente entre os periodos.
# Raiz N de X = X elevado a (1/N).
taxa_media_por_periodo = multiplicacao_total ** (1 / numero_de_periodos)  # Raiz enesima

# Tiramos 1 e multiplicamos por 100 para ler como porcentagem de crescimento medio.
crescimento_medio_percentual = (taxa_media_por_periodo - 1) * 100  # Em %

print("Crescimento total:", round(multiplicacao_total, 4), "vezes")         # Multiplicacao total
print("Raiz", numero_de_periodos, "de", round(multiplicacao_total, 4),
      "=", round(taxa_media_por_periodo, 4))                                # Mostra a raiz
print("Negocio: crescimento medio de", round(crescimento_medio_percentual, 2),
      "% por periodo.")                                                     # Interpreta

# A raiz quadrada tambem aparece no DESVIO PADRAO (espalhamento das vendas).
raiz_quadrada_exemplo = math.sqrt(144)  # sqrt = square root = raiz quadrada
print("Exemplo simples de raiz quadrada: raiz de 144 =", raiz_quadrada_exemplo, "\n")


# ----------------------------------------------------------------------------
# 5) LOGARITMOS  (PDF 5-Logaritmos)
#    Logaritmo responde: "a que expoente preciso elevar a base para chegar em X?".
#    E a pergunta inversa da potencia. No negocio: "quanto tempo para dobrar?".
# ----------------------------------------------------------------------------
print("------ 5) LOGARITMOS ------")  # Secao

crescimento_mensal = 1.05   # De novo 5% ao mes (igual ao item 3)
quantas_vezes_quero_crescer = 2  # Quero DOBRAR o faturamento (2 vezes)

# Pergunta: 1,05 elevado a QUANTOS meses = 2? Isso e um logaritmo.
# meses = log(2) / log(1,05). Usamos log natural (ln); a divisao cancela a base.
meses_para_dobrar = math.log(quantas_vezes_quero_crescer) / math.log(crescimento_mensal)

print("Crescendo 5% ao mes, dobrar o faturamento leva:",
      round(meses_para_dobrar, 2), "meses.")  # Mostra o resultado do logaritmo

# Logaritmo tambem serve para "encolher" numeros muito grandes numa escala leitura.
faturamento_gigante = 1000000.00  # Um milhao de reais
escala_log = math.log10(faturamento_gigante)  # log na base 10: quantos zeros, basicamente

print("log10 de 1.000.000 =", escala_log,
      "(ou seja, 10 elevado a 6 = 1 milhao).")  # Interpreta a escala log
print("Negocio: log ajuda a comparar valores muito diferentes num grafico so.\n")

print("====== FIM DA AULA 1 ======")  # Encerramento