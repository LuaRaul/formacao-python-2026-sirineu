#MINI-PROJETO FINAL
#Sistema Básico de Gestão (Clientes, Produtos e Usuários)
#Estruturas de Dados Utilizadas
#Configurações do sistema (TUPLA – dados fixos)
configuracoes = ("Sistema Ativo", "Versão 1.0")

#Listas principais (armazenamento geral)
clientes = []
produtos = []
usuarios = []

#CRUD – Cadastro de Clientes
#Criar cliente
def adicionar_cliente():
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")

    cliente = {
        "nome": nome,
        "telefone": telefone
    }

    clientes.append(cliente)
    print("Cliente adicionado com sucesso!")

#Listar clientes
def listar_clientes():
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
    else:
        for i, cliente in enumerate(clientes):
            print(i, "-", cliente["nome"], "-", cliente["telefone"])

#Atualizar cliente
def atualizar_cliente():
    listar_clientes()
    indice = int(input("Digite o número do cliente: "))

    novo_nome = input("Novo nome: ")
    novo_telefone = input("Novo telefone: ")

    clientes[indice]["nome"] = novo_nome
    clientes[indice]["telefone"] = novo_telefone

    print("Cliente atualizado!")

#Remover cliente
def remover_cliente():
    listar_clientes()
    indice = int(input("Digite o número do cliente para remover: "))

    clientes.pop(indice)
    print("Cliente removido!")

#CRUD – Lista de Produtos
#Adicionar produto
def adicionar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))

    produto = {
        "nome": nome,
        "preco": preco
    }

    produtos.append(produto)
    print("Produto adicionado!")

#Listar produtos
def listar_produtos():
    for produto in produtos:
        print(produto["nome"], "- Kz", produto["preco"])

#CRUD – Usuários do Sistema
def adicionar_usuario():
    nome = input("Nome do usuário: ")
    ativo = input("Ativo? (sim/não): ")

    status = True if ativo == "sim" else False

    usuario = {
        "nome": nome,
        "ativo": status
    }

    usuarios.append(usuario)

#Mostrar usuários ativos
def listar_usuarios_ativos():
    for usuario in usuarios:
        if usuario["ativo"]:
            print(usuario["nome"])

#Mostrar configurações do sistema
def mostrar_configuracoes():
    for config in configuracoes:
        print(config)

#MENU INTERATIVO (aplicando ciclos + decisões)
while True:

    print("\n--- MENU ---")
    print("1 - Adicionar cliente")
    print("2 - Listar clientes")
    print("3 - Atualizar cliente")
    print("4 - Remover cliente")
    print("5 - Adicionar produto")
    print("6 - Listar produtos")
    print("7 - Adicionar usuário")
    print("8 - Listar usuários ativos")
    print("9 - Ver configurações")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        adicionar_cliente()
    elif opcao == "2":
        listar_clientes()
    elif opcao == "3":
        atualizar_cliente()
    elif opcao == "4":
        remover_cliente()
    elif opcao == "5":
        adicionar_produto()
    elif opcao == "6":
        listar_produtos()
    elif opcao == "7":
        adicionar_usuario()
    elif opcao == "8":
        listar_usuarios_ativos()
    elif opcao == "9":
        mostrar_configuracoes()
    elif opcao == "0":
        print("Sistema encerrado.")
        break
    else:
        print("Opção inválida!")
        
'''🚀 DESAFIOS PARA OS ALUNOS
Desafio 1

Adicionar busca de cliente por nome

Desafio 2

Calcular total de preços dos produtos

Desafio 3

Contar quantos clientes existem

Desafio 4

Criar confirmação antes de apagar cliente
'''