# 1 
# # cont = 0
# # for i in range(1,11):
# #     valor = int(input("Digite o Valor: ")) 
# #     resto = valor % 2
# #     if resto ==0:
# #         print("Par")
# #         cont = cont + 1
# #     else:
# #         print("Impar")
# # print(cont)

# 2
# nota = 0
# soma = 0
# qtd = 0
# while nota != -1:
#     nota = int(input("Digite uma nota: "))
#     if 0< nota <= 10:
#         qtd = qtd + 1
#         soma = soma + nota
# media = soma / qtd
# print(media)

# 3
maior = 0
menor = 0
numero = 0
while numero != 0:
    valor = int(input("digite um valor: "))
    if maior > numero > menor:
        print(maior)
        print(menor)
    else:
        print("numero não valido")
