# Faça um programa que leia a ota de um aluno e mostre:
#  - "Aprovado" se a nota for maior ou igual a 7
#  - "Recuperação" se a nota for entre 5 e 6.9
#  - "Reprovado" se a nota for menor que 5

nota = float(input("Digite a nota do aluno: "))
if nota >= 7:
    print("Aprovado")
elif 5 <= nota < 7:
    print("Recuperação")
else:
    print("Reprovado")
