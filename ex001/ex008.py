# Escreva um programa que leia um número inteiro e mostre se ele é positivo, negativo ou zero, usando if, elif e else
numero = int(input("Digite um número inteiro: "))
if numero > 0:
    print(f"O número {numero} é positivo.")
elif numero < 0:
    print(f"O número {numero} é negativo.")
else:
    print("O número é zero.")
    