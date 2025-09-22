# peça ao usuário um número e mostre a soma de todos os úmeros de 1 até esse número.
n = int(input("Digite um número: "))
soma = 0
for i in range(1, n + 1):
    soma += i
print("A soma de todos os números de 1 até", n, "é:", soma)
 