# view.py
# Camada de APRESENTACAO.
# Aqui ficam apenas as funcoes que mostram coisas na tela
# e que leem o que o usuario digita. Nada de JSON nem regras aqui.


def colorir(texto, cor="branco", fundo=None, estilo=None):
    cores = {
        "preto": 30,
        "vermelho": 31,
        "verde": 32,
        "amarelo": 33,
        "azul": 34,
        "magenta": 35,
        "ciano": 36,
        "branco": 37
    }
    fundos = {
        "preto": 40,
        "vermelho": 41,
        "verde": 42,
        "amarelo": 43,
        "azul": 44,
        "magenta": 45,
        "ciano": 46,
        "branco": 47
    }
    estilos = {
        "normal": 0,
        "negrito": 1,
        "sublinhado": 4
    }
    codigos = []
    if estilo in estilos:
        codigos.append(str(estilos[estilo]))
    if cor in cores:
        codigos.append(str(cores[cor]))
    if fundo in fundos:
        codigos.append(str(fundos[fundo]))
    sequencia = ";".join(codigos)
    return f"\033[{sequencia}m{texto}\033[0m"


# ---------------- TITULOS E MENUS ----------------
def mostrar_titulo(texto):
    print()
    print(colorir("=" * 50, "ciano"))
    print(colorir(texto.center(50), "ciano", estilo="negrito"))
    print(colorir("=" * 50, "ciano"))


def mostrar_menu():
    mostrar_titulo("QUITANDA - CONTROLE DE PRODUTOS")
    print(colorir("1", "amarelo") + " - Cadastrar produto")
    print(colorir("2", "amarelo") + " - Listar produtos da banca")
    print(colorir("3", "amarelo") + " - Buscar produto por ID")
    print(colorir("4", "amarelo") + " - Atualizar produto")
    print(colorir("5", "amarelo") + " - Registrar venda ou descarte")
    print(colorir("6", "amarelo") + " - Excluir produto")
    print(colorir("0", "amarelo") + " - Sair")


def mostrar_menu_atualizacao():
    print(colorir("O que deseja atualizar?", "ciano", estilo="negrito"))
    print(colorir("1", "amarelo") + " - Nome")
    print(colorir("2", "amarelo") + " - Tipo de venda")
    print(colorir("3", "amarelo") + " - Preco")
    print(colorir("4", "amarelo") + " - Adicionar estoque (reposicao)")


def mostrar_menu_saida():
    print(colorir("Qual o motivo da saida?", "ciano", estilo="negrito"))
    print(colorir("1", "amarelo") + " - Venda")
    print(colorir("2", "amarelo") + " - Descarte (produto estragado)")


# ---------------- ENTRADA DE DADOS ----------------
def ler_dado(mensagem):
    return input(mensagem).strip()


def pausar():
    input(colorir("\nPressione Enter para continuar...", "magenta"))


# ---------------- MENSAGENS ----------------
def mostrar_sucesso(mensagem):
    print(colorir("[OK] " + mensagem, "verde"))


def mostrar_erro(mensagem):
    print(colorir("[ERRO] " + mensagem, "vermelho"))


def mostrar_alerta(mensagem):
    print(colorir("[AVISO] " + mensagem, "amarelo"))


# ---------------- LISTAGEM ----------------
def formatar_quantidade(quantidade, tipo_venda):
    # :g tira o ".0" dos numeros inteiros (ex: 10.0 vira 10)
    if tipo_venda == "kg":
        return f"{quantidade:g} kg"
    return f"{quantidade:g} un"


def mostrar_produtos(lista):
    if len(lista) == 0:
        mostrar_alerta("Nenhum produto cadastrado.")
        return

    cabecalho = f"{'ID':<4}{'NOME':<16}{'TIPO':<9}{'PRECO':<12}{'ESTOQUE':<11}{'PERDAS':<10}"
    print(colorir(cabecalho, "branco", estilo="negrito"))
    print("-" * 62)

    for produto in lista:
        preco = f"R$ {produto['preco']:.2f}"
        estoque = formatar_quantidade(produto["quantidade"], produto["tipo_venda"])
        perdas = formatar_quantidade(produto["perdas"], produto["tipo_venda"])
        linha = (f"{produto['id']:<4}{produto['nome'][:15]:<16}"
                 f"{produto['tipo_venda']:<9}{preco:<12}{estoque:<11}{perdas:<10}")
        if produto["quantidade"] == 0:
            print(colorir(linha + "ESGOTADO", "amarelo"))
        else:
            print(linha)
