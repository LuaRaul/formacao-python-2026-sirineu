clientes =[]
produtos =[]
usuarios =[]
configuracoes = ("Sistema Activo","Versão 1.0","Modo Simples")

def adicionar_cliente(id,nome,telefone):
    cliente ={
        "id":id,
        "nome":nome,
        "telefone":telefone
    }
    clientes.append(cliente)