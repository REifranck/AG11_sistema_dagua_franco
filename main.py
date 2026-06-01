"""
==================================================
WATER LEVEL MONITOR PRO v1.0
Sistema Inteligente de Monitoramento Hídrico
==================================================

Projeto desenvolvido em Python utilizando:
- Listas
- Funções
- Biblioteca Colorama
- Simulação automática

Autor: Franco Carlos Nunes Meneses
"""

# ==================================================
# IMPORTAÇÕES
# ==================================================

import os
import time
from datetime import datetime

from colorama import Fore, Style, init

# Inicializa o Colorama
# autoreset=False permite controlar manualmente o reset
init(autoreset=False)

# ==================================================
# LISTA DE NÍVEIS
# ==================================================

# A lista simula os níveis do reservatório.
# O sistema percorre automaticamente cada nível.
niveis = [1, 2, 3, 4, 5]


# ==================================================
# FUNÇÃO PARA LIMPAR O TERMINAL
# ==================================================

def limpar_tela():
    """
    Limpa o terminal de acordo com o sistema operacional.
    Compatível com Windows, Linux e MacOS.
    """

    os.system("cls" if os.name == "nt" else "clear")


# ==================================================
# FUNÇÃO DO CABEÇALHO
# ==================================================

def exibir_cabecalho():
    """
    Exibe o cabeçalho principal do sistema.
    """

    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    print(Fore.CYAN + "=" * 50)
    print("WATER LEVEL MONITOR PRO v1.0")
    print("Sistema Inteligente de Monitoramento Hídrico")
    print("=" * 50)

    print(Fore.WHITE + f"\nData/Hora Atual: {agora}")

    print(Fore.GREEN + "Status do Sistema: ONLINE")
    print(Fore.GREEN + "Sensores: OPERACIONAIS")

    print(Fore.CYAN + "\n" + "=" * 50 + "\n")


# ==================================================
# FUNÇÃO DE ALERTA
# ==================================================

def exibir_alerta(mensagem, cor):
    """
    Exibe mensagens de alerta coloridas.
    """

    print(cor + "Mensagem:")
    print(mensagem + Style.RESET_ALL)


# ==================================================
# FUNÇÃO PRINCIPAL DE EXIBIÇÃO
# ==================================================

def exibir_nivel(nivel):
    """
    Exibe informações do reservatório
    de acordo com o nível atual.
    """

    # Dicionário contendo todas as configurações
    # de cada nível do reservatório.
    dados = {
        1: {
            "status": "MUITO BAIXO (CRÍTICO)",
            "cor": Fore.RED,
            "barra": "█░░░░░░░░░",
            "capacidade": "20%",
            "mensagem": (
                "⚠ ALERTA CRÍTICO\n"
                "Reservatório próximo do esgotamento"
            )
        },

        2: {
            "status": "BAIXO",
            "cor": Fore.YELLOW,
            "barra": "███░░░░░░░",
            "capacidade": "40%",
            "mensagem": (
                "⚠ ATENÇÃO\n"
                "Nível abaixo do ideal"
            )
        },

        3: {
            "status": "MÉDIO",
            "cor": Fore.GREEN,
            "barra": "█████░░░░░",
            "capacidade": "60%",
            "mensagem": "✅ STATUS NORMAL"
        },

        4: {
            "status": "ALTO",
            "cor": Fore.CYAN,
            "barra": "███████░░░",
            "capacidade": "80%",
            "mensagem": "ℹ Nível satisfatório"
        },

        5: {
            "status": "MUITO ALTO",
            "cor": Fore.BLUE,
            "barra": "██████████",
            "capacidade": "100%",
            "mensagem": (
                "⚠ ALERTA DE CAPACIDADE\n"
                "Reservatório próximo do limite máximo"
            )
        }
    }

    info = dados[nivel]

    print(Fore.WHITE + "Sensor ID: WT-001")

    print(
        Fore.WHITE +
        f"Nível Atual: {nivel}"
    )

    print(
        info["cor"] +
        f"Status: {info['status']}"
    )

    print(
        Fore.WHITE +
        f"Capacidade: {info['capacidade']}"
    )

    print(Fore.WHITE + "\nIndicador:\n")

    print(info["cor"] + info["barra"])

    print()

    exibir_alerta(info["mensagem"], info["cor"])

    print(Fore.WHITE + "\n" + "-" * 45)
    print(Style.RESET_ALL)


# ==================================================
# FUNÇÃO PRINCIPAL
# ==================================================

def iniciar_monitoramento():
    """
    Inicia o ciclo de monitoramento automático.
    """

    while True:

        # Percorre automaticamente todos os níveis
        for nivel in niveis:

            limpar_tela()

            exibir_cabecalho()

            exibir_nivel(nivel)

            # Aguarda alguns segundos antes
            # de exibir o próximo estado
            time.sleep(3)


# ==================================================
# EXECUÇÃO PRINCIPAL
# ==================================================

if __name__ == "__main__":

    try:
        iniciar_monitoramento()

    except KeyboardInterrupt:

        print(
            Fore.RED +
            "\nSistema encerrado pelo usuário."
        )

        print(Style.RESET_ALL)

