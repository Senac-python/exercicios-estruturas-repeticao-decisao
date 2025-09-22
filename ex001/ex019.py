# Peça ao usuário um número e mostre a contagem regressiva de n até 0, usando for.
n = int(input("Digite um número: "))
for i in range(n, -1, -1):
    print(i)
# Dica: use a função range() com três argumentos para contar de n até 0.
