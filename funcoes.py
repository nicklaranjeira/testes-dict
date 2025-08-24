from classes import *
import os
alunos = {}

def menu():
    print('Qual operação você deseja realizar?\n')
    print("1- Cadastro\n2- Consulta dos cadastrados\n3-Listagem de todos os cadastrados\n4- Sair")
    operacao = int(input("---->"))
    if operacao == 1:
        os.system('cls')
        cadastro()
    if operacao ==2:
        os.system('cls')
        consulta()
    if operacao == 3:
        os.system('cls')
        listagem()
    if operacao == 4:
        print("Saindo....")
        os.system("pause")

def cadastro():
    while True:
        print("Escolha:\n1- Primeiro ano do E.M\n2- Segundo ano do E.M\n3- Terceiro ano do E.M")
        escolha = int(input("----->"))
        if escolha == 1:
            os.system('cls')
            print("Informe as seguintes informações:\n")
            nome  = input("informe o nome do aluno: ")
            idade = input("Informe a idade do aluno: ")
            peso = input("Informe o peso do aluno: ")
            alunos[len(alunos)+ 1] = primeiro_ano(nome=nome, idade=idade, peso=peso) # soma do tamamho do dicionário + 1 = Chave
            break

        if escolha == 2: 
            os.system('cls')
            print("Informe as seguintes informações:\n")
            nome  = input("informe o nome do aluno: ")
            idade = input("Informe a idade do aluno: ")
            peso = input("Informe o peso do aluno: ")
            alunos[len(alunos)+ 1] = segundo_ano(nome=nome, idade=idade, peso=peso) # soma do tamamho do dicionário + 1 = Chave
            break
    add_another = input("Você deseja adicionar outro aluno? (y/n)\n---->").lower()
    if add_another == 'y':
        os.system('cls')
        cadastro()
    if add_another == 'n':
        os.system('cls')
        menu()



def consulta():
    print("Você deseja consultar alunos de qual série?\n1- Primeiro ano do E.M\n2- Segundo ano do E.M\n3- Terceiro ano do E.M\n4- Todos eles")
    consulta = int(input("---->"))
    if consulta == 1:
        os.system('cls')
        for chave, valor in alunos.items():
            print(f"{chave}- {valor.getNome()} - {valor.getIdade()} - {valor.getPeso()}")
    if consulta == 2:
        os.system('cls')
        for chave, valor in alunos.items():
            print(f"{chave}- {valor.getNome()} - {valor.getIdade()} - {valor.getPeso()}")

def listagem():
    for chave, valor in alunos.items():
            print(f"{chave}- {valor.getNome()} - {valor.getIdade()} - {valor.getPeso()}")