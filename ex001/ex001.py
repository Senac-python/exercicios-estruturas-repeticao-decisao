# Escreva um programa que peça um número ao usuário e diga se ele é par ou ímpar usando if e else
numero = int(input("Digite um número: "))
if numero % 2 == 0:
    print(f"O número {numero} é par.")  
else:
    print(f"O número {numero} é ímpar.")