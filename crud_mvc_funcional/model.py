# model.py
# Camada de DADOS e PERSISTENCIA.
# Aqui ficam apenas as funcoes que mexem na lista de produtos
# e no arquivo produtos.json. NAO usamos input() nem print() aqui.

import json
import os

# O arquivo JSON fica na mesma pasta deste arquivo
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "produtos.json")

# Lista principal do programa. Cada produto e um dicionario.
produtos = []


def carregar_dados():
    """Le o arquivo JSON e coloca os produtos na lista."""
    global produtos
    if not os.path.exists(ARQUIVO):
        produtos = []
        return produtos
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            produtos = json.load(arquivo)
    except (json.JSONDecodeError, OSError):
        # Se o arquivo estiver vazio ou com defeito, comeca do zero
        produtos = []
    return produtos


def salvar_dados():
    """Grava a lista de produtos no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(produtos, arquivo, indent=4, ensure_ascii=False)


def gerar_id():
    """Gera um id unico: o maior id existente + 1."""
    maior = 0
    for produto in produtos:
        if produto["id"] > maior:
            maior = produto["id"]
    return maior + 1


# ---------------- CREATE ----------------
def criar_produto(nome, tipo_venda, preco, quantidade):
    """Cria o dicionario do produto e adiciona na lista."""
    produto = {
        "id": gerar_id(),
        "nome": nome,
        "tipo_venda": tipo_venda,   # "kg" ou "unidade"
        "preco": preco,             # preco por kg ou por unidade
        "quantidade": quantidade,   # quanto tem na banca
        "perdas": 0                 # quanto ja foi descartado
    }
    produtos.append(produto)
    return produto


# ---------------- READ ----------------
def listar_produtos():
    """Retorna todos os produtos."""
    return produtos


def buscar_produto(id_produto):
    """Procura um produto pelo id. Retorna None se nao achar."""
    for produto in produtos:
        if produto["id"] == id_produto:
            return produto
    return None


# ---------------- UPDATE ----------------
def atualizar_produto(id_produto, campo, novo_valor):
    """Troca o valor de um campo do produto."""
    produto = buscar_produto(id_produto)
    if produto is None:
        return False
    produto[campo] = novo_valor
    return True


# ---------------- DELETE ----------------
def excluir_produto(id_produto):
    """Remove o produto da lista."""
    produto = buscar_produto(id_produto)
    if produto is None:
        return False
    produtos.remove(produto)
    return True

