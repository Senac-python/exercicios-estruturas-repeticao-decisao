# peça um número ao usuário e mostre a sequencia de números ímpares de 1 até esse número, usando for.
n = int(input("Digite um número: "))
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)
# Dica: use o operador módulo (%) para verificar se um número é ímpar.
# Exemplo de saída:
# Digite um número: 10
# 1
# 3
# 5
# 7
# 9
# Teste o programa com diferentes números para garantir que funciona como esperado.