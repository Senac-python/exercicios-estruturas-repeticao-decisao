# escreva um programa que leia 10 números e conte quantos deles são pares e quantos são ímpares.
pares = 0
impares = 0
for i in range(10):
    n = int(input("Digite um número: "))
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1
print("Quantidade de números pares:", pares)
print("Quantidade de números ímpares:", impares)
# Dica: use o operador módulo (%) para verificar se um número é par ou ímpar.
# Exemplo de saída:
# Digite um número: 5
# Digite um número: 8
# Digite um número: 13
# Digite um número: 22
# Digite um número: 7
# Digite um número: 4
# Digite um número: 10
# Digite um número: 3
# Digite um número: 6
# Digite um número: 9
# Quantidade de números pares: 5
# Quantidade de números ímpares: 5
# Teste o programa com diferentes números para garantir que funciona como esperado.5
