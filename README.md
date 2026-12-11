# Sistema de Controle da Quitanda – CRUD MVC em Python

Avaliação Paralela – Programação I
IF Baiano – Campus Senhor do Bonfim – Curso Técnico em Informática

**Aluno Gustavo dos Santos Oliveira

---

## 1. Situação-problema escolhida

**Opção 6 – Controle de Bancas e Produtos Frescos**

O proprietário de uma quitanda recebe diariamente frutas, verduras e legumes de produtores locais. Alguns produtos são vendidos por **quilo (kg)** e outros por **unidade**, e as perdas por estrago não eram registradas. O sistema permite cadastrar os produtos do dia, consultar o que está disponível na banca, registrar vendas e descartes (atualizando o estoque) e excluir itens no fim do expediente.

- **Ator (usuário):** Vendedor da quitanda.
- **Dados armazenados de cada produto:** id, nome, tipo de venda (kg ou unidade), preço, quantidade disponível e total de perdas.

### Regras de negócio

| Código | Regra |
|---|---|
| RN01 | O tipo de venda só pode ser `kg` ou `unidade`. |
| RN02 | O preço não pode ser negativo nem zero. |
| RN03 | Não é permitido vender ou descartar uma quantidade maior que a disponível na banca. |
| RN04 | Quantidades informadas devem ser maiores que zero. |

---

## 2. Levantamento de Requisitos

### Requisitos Funcionais (RF)

| Código | Descrição |
|---|---|
| RF01 | Cadastrar produto (nome, tipo de venda, preço e quantidade recebida). |
| RF02 | Listar todos os produtos disponíveis na banca. |
| RF03 | Buscar um produto pelo ID. |
| RF04 | Atualizar nome, tipo de venda ou preço de um produto. |
| RF05 | Repor estoque (adicionar quantidade recebida). |
| RF06 | Registrar venda, diminuindo o estoque e mostrando o valor total. |
| RF07 | Registrar descarte de produto estragado, diminuindo o estoque e somando nas perdas. |
| RF08 | Excluir produto, com confirmação. |
| RF09 | Impedir cadastro ou atualização com tipo de venda inválido (RN01). |
| RF10 | Impedir cadastro ou atualização com preço negativo ou zero (RN02). |
| RF11 | Bloquear venda ou descarte com quantidade maior que a disponível (RN03). |
| RF12 | Destacar na listagem os produtos esgotados. |

### Requisitos Não Funcionais (RNF)

| Código | Descrição |
|---|---|
| RNF01 | Código modularizado em arquitetura MVC funcional (model, view, controller, main). |
| RNF02 | Persistência automática no arquivo `produtos.json` após cada alteração. |
| RNF03 | Interface em terminal com saída colorida usando a função `colorir()`. |
| RNF04 | Tratamento de exceções e entradas inválidas sem encerrar o programa. |
| RNF05 | Feito em Python 3, usando apenas bibliotecas padrão (`json` e `os`). |
| RNF06 | Cada produto recebe um ID único gerado automaticamente. |

---

## 3. Arquitetura MVC

```
crud_mvc_funcional/
├── model.py        # Dados e persistência (lista de dicionários + JSON)
├── view.py         # Telas, menus, mensagens coloridas e input()
├── controller.py   # Validações, regras de negócio e ligação view <-> model
├── main.py         # Ponto de entrada e laço principal
└── produtos.json   # Gerado automaticamente ao executar
```

- **model.py** guarda os produtos em uma lista de dicionários. Tem as funções `carregar_dados()` e `salvar_dados()` para o JSON e as funções do CRUD: `criar_produto()`, `listar_produtos()`, `buscar_produto()`, `atualizar_produto()` e `excluir_produto()`. Não usa `input()` nem `print()`.
- **view.py** contém a função `colorir()` e as funções que mostram menus, listagens e mensagens (sucesso em verde, alerta em amarelo e erro em vermelho), além de ler o que o usuário digita. Não acessa o JSON nem aplica regras.
- **controller.py** pede os dados pela view, valida tudo (campos vazios, números inválidos, ID inexistente e regras de negócio), repete a pergunta quando há erro e, quando está tudo certo, chama o model e salva no JSON.
- **main.py** carrega os dados e roda o laço do menu até o usuário escolher **0 – Sair**.

### Exemplo do arquivo `produtos.json`

```json
[
    {
        "id": 1,
        "nome": "Tomate",
        "tipo_venda": "kg",
        "preco": 6.5,
        "quantidade": 15.0,
        "perdas": 0
    }
]
```

---

## 4. Artefatos (pasta `docs/`)

### Links para abrir os diagramas direto no draw.io

**Diagrama de casos de uso:**

https://app.diagrams.net/#G1rHwv4jfsg0hNBVZkjqrZxhURnHDF6ZQY#%7B%22pageId%22%3A%22d1%22%7D

**Diagrama de Atividade:**

https://app.diagrams.net/#G1cxUtcUWRox7gYG_08544nTxkytM6H-xC#%7B%22pageId%22%3A%22d1%22%7D

| Artefato | Arquivo |
|---|---|
| Wireframe da interface | `docs/wireframe.png` |
| Diagrama de Casos de Uso | `docs/diagrama_casos_de_uso.drawio` / `.png` |
| Diagrama de Atividades (Registrar venda ou descarte) | `docs/diagrama_atividades.drawio` / `.png` |

![Wireframe](docs/wireframe.png)
![Casos de uso](docs/diagrama_casos_de_uso.png)
![Atividades](docs/diagrama_atividades.png)

---

## 5. Como executar

1. Instale o **Python 3** (https://www.python.org).
2. Baixe ou clone este repositório:
   ```
   git clone <link-do-repositorio>
   ```
3. Entre na pasta do código:
   ```
   cd crud_mvc_funcional
   ```
4. Execute o programa:
   ```
   python main.py
   ```

