# main.py
# Ponto de entrada do sistema: inicializa e roda o laco principal.

import os
import controller

# Faz as cores funcionarem no terminal do Windows
os.system("")

# Carrega os dados do arquivo produtos.json
controller.iniciar()

# Laco principal: repete o menu ate o usuario escolher 0 (Sair)
continuar = True
while continuar:
    try:
        continuar = controller.executar_menu()
    except KeyboardInterrupt:
        print("\nPrograma encerrado.")
        continuar = False
