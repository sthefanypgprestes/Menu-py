# - *- coding: utf-8 -*-

#Solicita um número ao usuário
numero = int(input("Digite um número:"))

# Verifica se é par ou ímpar
if numero % 2 == 0:
    print(f"O número {numero} é PAR.")
else:
    print(f"O número {numero} é ÍMPAR.")

print("Final do programa")