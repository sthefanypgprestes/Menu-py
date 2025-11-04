# -*- coding: utf-8 -*-

# Programa: Multiplicador interativo
import os

while True:
    # Solicita os dois números ao usuário
    os.system("cls")
    numero1 = float(input("Digite o primeiro número:"))
    numero2 = float(input("Digite o segundo número:"))

    # Calcula a multiplicação:
    resultado = numero1 * numero2

    # Exibe o resultado:
    print(f"resultado de {numero1} * {numero2} é: {resultado}")

    # Pergunta se o usuário deseja continuar:
    continuar = input("Deseja fazer outro cálculo? (s/n): ").strip().lower()

    # Se o usuário digitar 'n' , o programa encerra:
    if continuar != 's':
        print("\nPrograma encerrado. Até logo!")
        break
    
print("-" * 80) #Separador visual