ARQUIVO = 'produto.txt'

def carregar():
    arq = open(ARQUIVO, 'a')
    arq.close()

    produtos = {}
    arq = open(ARQUIVO, 'r')
    for linha in arq:
        linha = linha.strip()

        if linha != '':
            partes = linha.split(';')
            codigo = int(partes[0])
            produtos[codigo] = {
                'nome': partes[1],
                'preco': float(partes[2]),
                'quantidade': int(partes[3])
            }

    arq.close()
    return produtos

def salvar(produtos):
    arq = open(ARQUIVO, 'w')

    for codigo in produtos:
        p = produtos[codigo]
        linha = str(codigo) + ';' + p['nome'] + ';' + str(p['preco']) + ';' + str(p['quantidade'])
        arq.write(linha + '\n')

    arq.close()

def ler_inteiro(mensagem):
    while True:
        texto = input(mensagem)
        if texto.isdigit():
            return int(texto)
        print('Digite apenas números inteiros.')

def ler_preco(mensagem):
    while True:
        texto = input(mensagem).replace(',', '.')
        if texto.replace('.', '', 1).isdigit():
            preco = float(texto)
            if preco > 0:
                return preco
        print('Preço inválido.')

def ler_nome(mensagem):
    while True:
        nome = input(mensagem).strip()
        if nome != '' and ';' not in nome:
            return nome
        print('Não pode nome vazio ou ";".')

def cadastrar(produtos):
    codigo = ler_inteiro('Código: ')
    if codigo in produtos:
        print('Já existe um produto com esse código.')
        return
    nome = ler_nome('Nome: ')
    preco = ler_preco('Preço: ')
    quantidade = ler_inteiro('Quantidade em estoque: ')
    produtos[codigo] = {'nome': nome, 'preco': preco, 'quantidade': quantidade}
    salvar(produtos)
    print('Produto cadastrado :3')

def listar(produtos):
    if len(produtos) == 0:
        print('Nenhum produto cadastrado.')
        return
    for codigo in produtos:
        p = produtos[codigo]
        print(codigo, '-', p['nome'], '| R$', p['preco'], '| Estoque:', p['quantidade'])

def pesquisar(produtos):
    codigo = ler_inteiro('Código a pesquisar: ')
    if codigo in produtos:
        p = produtos[codigo]
        print(codigo, '-', p['nome'], '| R$', p['preco'], '| Estoque:', p['quantidade'])
    else:
        print('Produto não encontrado :(')

def vender(produtos):
    codigo = ler_inteiro('Código do produto vendido: ')
    if codigo not in produtos:
        print('Produto não encontrado :(')
        return
    p = produtos[codigo]
    qtd = ler_inteiro('Quantidade vendida (em estoque: ' + str(p['quantidade']) + '): ')
    if qtd == 0:
        print('A quantidade deve ser pelo menos 1.')

    elif qtd > p['quantidade']:
        print('Estoque insuficiente!')

    else:
        p['quantidade'] = p['quantidade'] - qtd
        salvar(produtos)
        print('Venda registrada! Total: R$', qtd * p['preco'])
        if p['quantidade'] <= 5:
            print('Estoque baixo :(')
            
def editar(produtos):
    codigo = ler_inteiro('Código do produto a editar: ')
    if codigo not in produtos:
        print('Produto não encontrado :(')
        return
    p = produtos[codigo]
    print('Produto atual:', p['nome'], '| R$', p['preco'], '| Estoque:', p['quantidade'])
    print('1 - Nome')
    print('2 - Preço')
    print('3 - Quantidade em estoque')
    campo = input('O que deseja editar? ')

    match campo:
        case '1':
            p['nome'] = ler_nome('Novo nome: ')
        case '2':
            p['preco'] = ler_preco('Novo preço: ')
        case '3':
            p['quantidade'] = ler_inteiro('Nova quantidade: ')
        case _:
            print('Opção inválida.')
            return

    salvar(produtos)
    print('Produto atualizado :3')

produtos = carregar()

while True:
    total_produtos = len(produtos)
    total_estoque = 0

    for codigo in produtos:
        total_estoque += produtos[codigo]['quantidade']
        
    print('===== CONFEITARIA DOS PESADELOS =====')
    print('Produtos cadastrados:', total_produtos)
    print('Total de unidades em estoque:', total_estoque)

    print('1 - Cadastrar produtos')
    print('2 - Listar produtos')
    print('3 - Pesquisar produtos')
    print('4 - Registrar venda')
    print('5 - Editar produto')
    print('0 - Sair')

    opcao = input('Escolha uma opção: ')

    match opcao:

        case '1':
            cadastrar(produtos)

        case '2':
            listar(produtos)

        case '3':
            pesquisar(produtos)

        case '4':
            vender(produtos)
            
        case '5':
        	editar(produtos)

        case '0':
            salvar(produtos)
            print('Dados salvos! Até logo :3')
            break

        case _:
            print('Opção inválida.')