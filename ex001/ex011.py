# Faça um programa que leia 5 números e mostre qual deles é o maior e qual é o menor.
maior = 0
menor = 0
for i in range(5):
    n = int(input("Digite um número: "))
    if i == 0:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
print("O maior número é:", maior)
print("O menor número é:", menor)

