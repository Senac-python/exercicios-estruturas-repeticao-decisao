# Faça um programa que use while para pedir números ao usuário até que ele digite 0. No final, mostre a soma de todos os números digitados
soma = 0
numero = None
while numero != 0:
    numero = int(input("Digite um número (ou 0 para sair): "))
    soma += numero
print(f"A soma dos números digitados é: {soma}")
