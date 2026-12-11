# controller.py
# Camada de CONTROLE e REGRAS DE NEGOCIO.
# Faz a ponte entre a view (tela) e o model (dados).
# Todas as validacoes ficam aqui.

import model
import view

TIPOS_VALIDOS = ["kg", "unidade"]


def iniciar():
    """Carrega os dados do JSON quando o programa abre."""
    model.carregar_dados()


def salvar():
    """Salva no JSON e avisa se der problema."""
    try:
        model.salvar_dados()
    except OSError:
        view.mostrar_erro("Nao foi possivel salvar o arquivo produtos.json.")


# ============ FUNCOES DE LEITURA COM VALIDACAO ============
# Todas repetem a pergunta ate o usuario digitar algo valido.

def ler_texto(mensagem):
    while True:
        texto = view.ler_dado(mensagem)
        if texto == "":
            view.mostrar_erro("Este campo nao pode ficar vazio.")
        else:
            return texto


def ler_tipo_venda():
    while True:
        tipo = view.ler_dado("Tipo de venda (kg ou unidade): ").lower()
        if tipo in TIPOS_VALIDOS:
            return tipo
        view.mostrar_erro("Tipo de venda invalido! Digite apenas kg ou unidade.")


def ler_numero_positivo(mensagem, erro_regra):
    while True:
        texto = view.ler_dado(mensagem).replace(",", ".")
        if texto == "":
            view.mostrar_erro("Este campo nao pode ficar vazio.")
            continue
        try:
            numero = float(texto)
        except ValueError:
            view.mostrar_erro("Valor invalido! Digite apenas numeros (ex: 2.5).")
            continue
        if numero <= 0:
            view.mostrar_erro(erro_regra)
        else:
            return numero


def ler_preco():
    return ler_numero_positivo("Preco (R$): ", "O preco nao pode ser negativo nem zero.")


def ler_quantidade(mensagem):
    return ler_numero_positivo(mensagem, "A quantidade deve ser maior que zero.")


def ler_id():
    while True:
        texto = view.ler_dado("Digite o ID do produto: ")
        if texto.isdigit():
            return int(texto)
        view.mostrar_erro("O ID deve ser um numero inteiro.")


def escolher_produto():
    """Mostra a lista, pede o ID e devolve o produto (ou None)."""
    lista = model.listar_produtos()
    if len(lista) == 0:
        view.mostrar_alerta("Nenhum produto cadastrado ainda.")
        return None
    view.mostrar_produtos(lista)
    id_produto = ler_id()
    produto = model.buscar_produto(id_produto)
    if produto is None:
        view.mostrar_erro(f"Produto com ID {id_produto} nao encontrado.")
    return produto


# ============ OPERACOES DO CRUD ============

# CREATE
def cadastrar_produto():
    view.mostrar_titulo("CADASTRAR PRODUTO")
    nome = ler_texto("Nome do produto: ")
    tipo = ler_tipo_venda()
    preco = ler_preco()
    quantidade = ler_quantidade("Quantidade recebida: ")

    produto = model.criar_produto(nome, tipo, preco, quantidade)
    salvar()
    view.mostrar_sucesso(f"Produto '{nome}' cadastrado com ID {produto['id']}!")


# READ (todos)
def listar_produtos():
    view.mostrar_titulo("PRODUTOS DA BANCA")
    view.mostrar_produtos(model.listar_produtos())


# READ (um so)
def buscar_produto():
    view.mostrar_titulo("BUSCAR PRODUTO")
    if len(model.listar_produtos()) == 0:
        view.mostrar_alerta("Nenhum produto cadastrado ainda.")
        return
    id_produto = ler_id()
    produto = model.buscar_produto(id_produto)
    if produto is None:
        view.mostrar_erro(f"Produto com ID {id_produto} nao encontrado.")
    else:
        view.mostrar_produtos([produto])


# UPDATE
def atualizar_produto():
    view.mostrar_titulo("ATUALIZAR PRODUTO")
    produto = escolher_produto()
    if produto is None:
        return

    view.mostrar_menu_atualizacao()
    opcao = view.ler_dado("Escolha uma opcao: ")
    id_produto = produto["id"]

    if opcao == "1":
        novo_nome = ler_texto("Novo nome: ")
        model.atualizar_produto(id_produto, "nome", novo_nome)
    elif opcao == "2":
        novo_tipo = ler_tipo_venda()
        model.atualizar_produto(id_produto, "tipo_venda", novo_tipo)
    elif opcao == "3":
        novo_preco = ler_preco()
        model.atualizar_produto(id_produto, "preco", novo_preco)
    elif opcao == "4":
        adicional = ler_quantidade("Quantidade recebida para repor: ")
        novo_estoque = round(produto["quantidade"] + adicional, 3)
        model.atualizar_produto(id_produto, "quantidade", novo_estoque)
    else:
        view.mostrar_erro("Opcao invalida! Nada foi alterado.")
        return

    salvar()
    view.mostrar_sucesso("Produto atualizado com sucesso!")


# UPDATE (venda ou descarte) - operacao critica do diagrama de atividades
def registrar_saida():
    view.mostrar_titulo("REGISTRAR VENDA OU DESCARTE")
    produto = escolher_produto()
    if produto is None:
        return

    disponivel = produto["quantidade"]
    tipo = produto["tipo_venda"]
    if disponivel == 0:
        view.mostrar_alerta("Este produto esta esgotado.")
        return

    view.mostrar_menu_saida()
    motivo = view.ler_dado("Escolha 1 ou 2: ")
    while motivo != "1" and motivo != "2":
        view.mostrar_erro("Opcao invalida! Digite 1 para venda ou 2 para descarte.")
        motivo = view.ler_dado("Escolha 1 ou 2: ")

    # Regra de negocio: nao pode sair mais do que tem na banca
    texto_disponivel = view.formatar_quantidade(disponivel, tipo)
    while True:
        quantidade = ler_quantidade(f"Quantidade (disponivel: {texto_disponivel}): ")
        if quantidade > disponivel:
            view.mostrar_erro(f"Quantidade maior que o disponivel na banca ({texto_disponivel}).")
        else:
            break

    novo_estoque = round(disponivel - quantidade, 3)
    model.atualizar_produto(produto["id"], "quantidade", novo_estoque)

    if motivo == "1":
        total = quantidade * produto["preco"]
        mensagem = f"Venda registrada! Total: R$ {total:.2f}"
    else:
        novas_perdas = round(produto["perdas"] + quantidade, 3)
        model.atualizar_produto(produto["id"], "perdas", novas_perdas)
        mensagem = "Descarte registrado como perda."

    salvar()
    view.mostrar_sucesso(mensagem)
    view.mostrar_sucesso(f"Estoque atual: {view.formatar_quantidade(novo_estoque, tipo)}")


# DELETE
def excluir_produto():
    view.mostrar_titulo("EXCLUIR PRODUTO")
    produto = escolher_produto()
    if produto is None:
        return

    resposta = view.ler_dado(f"Tem certeza que deseja excluir '{produto['nome']}'? (s/n): ")
    if resposta.lower() == "s":
        model.excluir_produto(produto["id"])
        salvar()
        view.mostrar_sucesso("Produto excluido com sucesso!")
    else:
        view.mostrar_alerta("Exclusao cancelada.")


# ============ MENU PRINCIPAL ============
def executar_menu():
    """Mostra o menu e executa a opcao. Retorna False quando for sair."""
    view.mostrar_menu()
    opcao = view.ler_dado("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        buscar_produto()
    elif opcao == "4":
        atualizar_produto()
    elif opcao == "5":
        registrar_saida()
    elif opcao == "6":
        excluir_produto()
    elif opcao == "0":
        view.mostrar_sucesso("Dados salvos. Ate logo!")
        return False
    else:
        view.mostrar_erro("Opcao invalida! Escolha um numero de 0 a 6.")

    view.pausar()
    return True
