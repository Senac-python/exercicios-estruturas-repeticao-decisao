# Escreva um programa que peça ao usuário um númer n e imprima a tabuada desse número de 1 a 10, usando um for
n = int(input("Digite um número para ver a tabuada: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
    
