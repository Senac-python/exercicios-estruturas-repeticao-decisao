# Utilize um while para pedir a senha do usuário até que ele digite a senha correta "1234".
senha_correta = "1234"
senha_digitada = "" 
while senha_digitada != senha_correta:
    senha_digitada = input("Digite a senha: ")
print("Senha correta! Acesso permitido.")
# Quando o usuário digitar a senha correta, mostre uma mensagem de "Acesso permitido".
# Se a senha estiver incorreta, continue pedindo a senha.
# Dica: use um loop while que continue enquanto a senha digitada for diferente da senha correta.
# Exemplo de saída:
# Digite a senha: 1111
# Digite a senha: 2222
# Digite a senha: 1234
# Senha correta! Acesso permitido.
# Teste o programa com senhas incorretas e a senha correta para garantir que funciona como esperado.