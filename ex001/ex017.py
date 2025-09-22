# Faça um programa que simule um menu com as opções:
#   1. Dizer 'Olá" 
#   2. Dizer 'Tchau'
#   3. Sair
# use while para repetir até o usuário escolher 3

opcao = 0
while opcao != 3:
    print("Menu:")
    print("1. Dizer 'Olá'")
    print("2. Dizer 'Tchau'")
    print("3. Sair")
    opcao = int(input("Escolha uma opção (1-3): "))
    if opcao == 1:
        print("Olá!")
    elif opcao == 2:
        print("Tchau!")
    elif opcao == 3:
        print("Saindo...")
    else:
        print("Opção inválida, tente novamente.")
print("Programa encerrado.")
# Quando o usuário escolher 1, mostre "Olá"
# Quando o usuário escolher 2, mostre "Tchau"
# Quando o usuário escolher 3, mostre "Saindo..." e encerre o programa
# Se o usuário escolher uma opção inválida, mostre "Opção inválida, tente novamente." e mostre o menu novamente.
# Dica: use um loop while que continue enquanto a opção escolhida for diferente de 3.
# Exemplo de saída:
# Menu:
# 1. Dizer 'Olá'
# 2. Dizer 'Tchau'
# 3. Sair
# Escolha uma opção (1-3): 1
# Olá!
# Menu:
# 1. Dizer 'Olá'
# 2. Dizer 'Tchau'
# 3. Sair
# Escolha uma opção (1-3): 2
# Tchau!
# Menu:
# 1. Dizer 'Olá'
# 2. Dizer 'Tchau'
# 3. Sair
# Escolha uma opção (1-3): 4
# Opção inválida, tente novamente.
# Menu:
# 1. Dizer 'Olá'
# 2. Dizer 'Tchau'
# 3. Sair
# Escolha uma opção (1-3): 3
# Saindo...
# Programa encerrado.
# Teste o programa com diferentes opções para garantir que funciona como esperado.




