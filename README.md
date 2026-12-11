# Sistema de Controle da Quitanda – CRUD MVC em Python

Avaliação Paralela – Programação I
IF Baiano – Campus Senhor do Bonfim – Curso Técnico em Informática

**Aluno(a):** _seu nome aqui_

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

- [Abrir o Diagrama de Casos de Uso no draw.io](https://app.diagrams.net/#R3Zpbk5s2FMc%2FDTPtQ3e47%2BbRYTdtZ9KZtp4kzzI6BrVCh0rC9ubTVwJhw8K2mcRhvX6yODq6%2FfXj6IK9KKsOW8bBC%2F0Slfaiey8MSV3fUEYKSSp1I0Abkxc9eFHmjMZZkAo654woVMZCbR0fFFrn0Ge0y6XBsXB1%2BFmSuvwNKXDrf%2Bg8At%2F3uzL0sbPc9YZC9tUEJ8OafYa%2BpLM2jIIaOWpErlk9NuYoBOR6ZCNS4n7stkU%2BbrUmBUwM65zwqfUTo7rsrG%2F6UVj7L8CK0rWchi6jIr2vM6iSUNwPTK1uElH3CmbA%2BUDdrty7Z3KP%2FZIg9JcUUI%2BqK7IjvHGDWzOloSL9BGcotMSWF2qNfzRME2GT7QD0Yy%2BKxEZQsBX7XvR2XzIN65rkNndvMDC2UlfcPAUmuQOpmRF0xVkhjE2jddiattauRutlOOUZcpTmWaCA3qUDIojNs%2Bu%2BqQ4Oz4owQhKwAi0fjYsrcJwNR2PkHvenqU1jZysH05r0RuJwKo5VnyQ3Caf6%2FAwQbUb3dAo%2BglWyzxhobHipbbKp%2BCq3JU9Kvicb4L%2BjYpqhVXSDWmP1rNSDucBGcyYgO74s%2Fnl0vR3LGiZTXedkvTuDqo0%2F0fRD5pvu%2Bj9ZpAklSksi7XAk0kbjRGlTn4km8P8kDxn1wogSuNvmxm4awL9hkJPmd7DZngnZdKzt7VTaY7Acapueg9iptlP1BF3ZOHt6bweKdd5AJzH2yehNjdjIHJ6%2BKJrIAvRwoqc6SeBEs924hW8iKpgjKnREvTcxc4iT6qPlhoicvHK4gmRJuoJLoitYiq5wjq7I0fW2Ufk4WPm17a7%2F6%2F0rR2turf1%2BaIWXhFa4FFrRHFqxQ2ulG8LZ5ytaCqNgSaSiS0IqWgqpeA6pxCH1JxSs313toD0p%2BNi0xwkbxjS8dsDeLAlYfEmAxUsBlswBljrAHg45b9j1RKx40d17cklAJQsBxaa7yo9m3aNtkKKEdht2HG2xfhCmHS%2FMbJ9ZjV2qluBlkbe6xR%2FPRt12uw3zWepoukmT9DzUpU9uOYIvXSdvz0Adm2691oTvWvmhGpybbv5SKF65ssf3dIn3mUX%2FQfY%2FDRHapNuLPMpUbbS19N7v2gtZcf4T6ssoHvsLsizm7j9Srtuhdb9MmBXKip4Wzux%2Bnw%2B0WIMwLpSosr1DDcYyG893zHapvZwbXoL6Xx2T%2B0uyYURmS514RXAtKkYvqWJ4zSwudUQW0TWzuJiK8bWoGL%2Bkism1qJi8pIrpNbP4ne55zOPpy3ObN%2Fh83xv7PwScnNo%2FE0QP%2FwI%3D)
- [Abrir o Diagrama de Atividades no draw.io](https://app.diagrams.net/#R3Ztbj6s2EIB%2FDVL7sCvAgZDHbJLTHum0ahvpXB4dPAS3gDngXPb8%2BtoGAgTvpdvEq7CrzcbjMZdvxjNjIyy0SI8RTcBy7ZiV3EJLy3Vxnt8TircFTsv7DLgQWWhloUUtFMoZTqFSnnO6pwQTKIX4Tvz9BVta8gIX4vseMoLFf7YTH0IlxAUHeTjXpqQaT5zT4dPjLwXO498YgUTqHysNx7btagx5rCRBI9gWzWGcVrCmP6AZWUt3VF5fV5EzlnCa94UhyzIIeU%2BGi4Id%2BmoRS%2FpnzfEWBoJ1iJOh9AslPD6%2FL9nxK9Bt3JwauXVPihvtWlDGmLBDR6TIFYzxhuECkqTDtxr34Yne05UVkPHXDPhUj9jjZFff3WdhZCCsqC%2BQPza3XR5omuBMtB5iniZC6IivJRdOUNsI2UIg%2FC9ZsEQcQI5CkSd%2FpZxljZ4zEe36xCBc6Pjk1fe8CVgKvHgUKvWAhuJj3z8OrVHQpJbFXXu4s1qKa0%2FYng7dshJfalxPoHMH6NZipkCKb4Ac8l9E59tXQ0czOmA3gCaGiAl9xuwMka1%2BFMuC%2FQO6ngvAcqZeD5an8TMNK3QBUng4P1dlyJIYZDxWsTi3FsiaT9UnYkLi%2FbfI3UFesJ2c%2BzXrQ0w5rHMcyt6DCOV9U%2BAirJ1yonFegiGIQp1l%2FDCATXQhy9hnbqzxYyfQ2Ma%2FhG2GAWB1pBsqeSeCPFao5f0UjOw4kxlVNYEoHWmrj8vbN8Jk2jeCa5s0AhoY4WMWsSLFXcQ2Ya0dxuf2p6BsgjgZhiSFGI4y%2B1now5BvzNLNrnyZ7XkCjCI31MIk%2Fsb3%2FAu576wPEwUamLoy4hKZEJynYwiIUlX%2BS6s7TCGJmYXmXUe2szbsQybqXRHuyVUdPApC0NtkE3gT70IZd3pW2aGZN7CJa1%2FJwSNNTSxWFzKcYwk6hWz3umpFVPe57BfJd82xnBxvKGAkSCoWH5%2FwBpI%2FWEk5ZZnQ2TDOWdpRmCd0Kzs4yy9jhcA%2Br3sMFj6T5wofZQYmlqr1hHDuPncLHPduOdoSxzNa4njPZVfJ%2B%2FsOZ1xtGIwPtW8SNRlWk3922Noq0M%2BakP8wT0FlhxRTuVQXdpBKP6Tw9jJwcMZdV874utWofYkU7L4lBQttxZ1me2UZJ6FjTLxTzRS4WuIl6IUpsHKtYGbNJ9IkJWeVzxNa5qyqg5Z7SG7f%2FQNk1P3RW9y%2FG%2FbPYhDT2GR08yLwDM4L7A93GncbUeorI6mlbTsdfiqht8WzkORZlbCVIXMoCC5%2FHt%2B%2Bw2xqsjKaDm2Ck73CLKaF2uzJmHrg8H0n69R2G%2Bj%2B71LMjWvi9yAgEx3%2BwN0g378Ofsf2TfIPng5bYoFW4q1ydhWfyl0IZdmNZFeuVt%2BHv%2BMZ5B%2FR9I1b%2BDe%2BKBY5pY%2FdnZhbFR%2FtV0AnW1jXTVbwmG1ZhpNVK31oXd3um0aYZC6fj8qROWSV5AOVl6NU1YOo%2BtDOCac84fMwZQbaFSGcPf3huNgC7z7oGFIvIMFind8%2Fwf9C6IwAYfNYqEfQNUXQHQNBV0MQmSKIxkAQDQkSY7N4uD1oeQ%2B%2FN7vh3vL2eBLNnAZjPL0ReCRoCEbGCPo6j1yLMmkszlhtyZtAOR1DeJxoCHqmCAZjIOhpEoyxImc2vgSjKXnAGE%2FHHlV81LAkxspHxxmfc2qqSTAH1B2Vc2pYVnvIRliOYnHjaxBOjSGcjAHhVIMwMIZwDAuaZpO7t6CpNl6N7PMMUzYXl1s94wD1gGPP3pOquJji8Wu38U1q3rte014e66FV67FpHSn%2FqlS9uvWt09MOko1mzBvXpO57LgNc50YtOH2tBZ2u%2FU7WvKgFkTkLimb77o%2Fq67xC1Qib17ZaJfXKF1r9Cw%3D%3D)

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
   (no Linux/Mac pode ser `python3 main.py`)
5. Use os números do menu para escolher as operações. Os dados ficam salvos em `produtos.json` e continuam lá quando o programa é aberto de novo.
