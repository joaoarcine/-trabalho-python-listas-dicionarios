
# TRABALHO DE PYTHON
# Uso de Listas e Dicionários para Armazenamento de Dados

# Lista para armazenar os alunos
alunos = []

# Cadastro de alunos
def cadastrar_aluno():
    print("\n--- CADASTRO DE ALUNO ---")

    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    curso = input("Digite o curso: ")

    # Dicionário com as informações
    aluno = {
        "nome": nome,
        "idade": idade,
        "curso": curso
    }

    # Adicionando o aluno à lista
    alunos.append(aluno)

    print("\nAluno cadastrado com sucesso!")


# Exibição dos alunos cadastrados
def mostrar_alunos():
    print("\n--- LISTA DE ALUNOS ---")

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print("-------------------")
            print("Nome:", aluno["nome"])
            print("Idade:", aluno["idade"])
            print("Curso:", aluno["curso"])


# Pesquisa de alunos
def pesquisar_aluno():
    nome = input("Digite o nome do aluno: ")

    for aluno in alunos:
        if aluno["nome"].lower() == nome.lower():
            print("\nAluno encontrado!")
            print("Nome:", aluno["nome"])
            print("Idade:", aluno["idade"])
            print("Curso:", aluno["curso"])
            return

    print("Aluno não encontrado.")


# Menu principal
while True:
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1 - Cadastrar aluno")
    print("2 - Mostrar alunos")
    print("3 - Pesquisar aluno")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_aluno()
    elif opcao == "2":
        mostrar_alunos()
    elif opcao == "3":
        pesquisar_aluno()
    elif opcao == "4":
        print("Programa encerrado!")
        break
    else:
        print("Opção inválida!")
