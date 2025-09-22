# Leia a idade de 5 pessoas e mostre a média das idades
soma_idades = 0
for i in range(5):
    idade = int(input("Digite a idade da pessoa {}: ".format(i + 1)))
    soma_idades += idade
media_idades = soma_idades / 5
print("A média das idades é:", media_idades)
# Dica: use um loop for para ler as idades e acumular a soma, depois divida pela quantidade de pessoas para obter a média.
# Exemplo de saída:
# Digite a idade da pessoa 1: 25
# Digite a idade da pessoa 2: 30
# Digite a idade da pessoa 3: 22
# Digite a idade da pessoa 4: 28
# Digite a idade da pessoa 5: 35
# A média das idades é: 28.0
# Teste o programa com diferentes idades para garantir que funciona como esperado.

