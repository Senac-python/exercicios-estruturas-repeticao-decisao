# Escreva um programa que gere a tabuada de todos os números de 1 a 10, usando dois loops for aninhados.
for i in range(1, 11):
    print(f"Tabuada do {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print()  # Linha em branco para separar as tabuadas
# Dica: o loop externo deve iterar pelos números de 1 a 10, e o loop interno deve iterar pelos multiplicadores de 1 a 10.
