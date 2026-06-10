#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import time
import locale
from datetime import datetime


if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stdin.reconfigure(encoding='utf-8')
    except Exception:
        pass


def limpar_tela():
    if sys.platform == "win32":
        os.system("cls")
    else:
        os.system("clear")


def limpar_tela_animacao():
    print("\033[2J\033[H", end="")


def imprimir_data_hora():
    agora = datetime.now()
    buffer = agora.strftime("%d/%m/%Y %H:%M:%S")
    print(f"Data: {buffer}")


def imprimir_cabecalho():
    print("\033[0;33m----------[ Knowledge Solution Systems ]----------")
    imprimir_data_hora()
    print("==================================================")
    print("    ELEIÇÕES PRESIDENCIAIS - VOTAÇÃO")
    print("==================================================\033[0m")


def imprimir_candidatos():
    print("CANDIDATOS:")
    print("=================================================")
    print("1 - José das Couves")
    print("2 - Maria Gasolina")
    print("3 - Luiz Careca")
    print("4 - Sandra Rosa Madalena")
    print("5 - João de Barro")
    print("6 - Margarida Flores")
    print("--------------------------------------------------")
    print("7 - EM BRANCO")
    print("8 - NULO")
    print("--------------------------------------------------\n")


def imprimir_confirmacao(candidato):
    limpar_tela()
    imprimir_cabecalho()

    print("Candidato: ", end="")

    nomes = {
        1: "José da Couves",
        2: "Maria Gasolina",
        3: "Luiz Careca",
        4: "Sandra Rosa Madalena",
        5: "João de Barro",
        6: "Margarida Flores",
        7: "EM BRANCO",
        8: "NULO",
    }
    print(nomes.get(candidato, ""))

    print("\n\n<<< [ S ] para Concluir e [ N ] para corrigir >>>\n")


def cronometro():
    time.sleep(3)


def cronometro_zeresima():
    time.sleep(10)


def animacao():
    linhas_desenho = [
        "",
        "\033[0;32m",
        "       ,---------------------------,",
        "       |  /---------------------\\  |",
        "       | |                       | |",
        "       | |    Voto Concluído!    | |",
        "       | |                       | |",
        "       | |       Knowledge       | |",
        "       | |                       | |",
        "       |  \\_____________________/  |",
        "       |___________________________|",
        "     ,---\\_____     []     _______/----------,",
        "     /         /______________\\             /|",
        "    /___________________________________ /  | ___",
        "   |                                   |   |    )",
        "   |  _ _ _                 [-------]  |   |   (",
        "   |  o o o                 [-------]  |  /    _)_",
        "   |__________________________________ |/     /  /",
        "   /-------------------------------------/|  ( )/",
        "  /-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/ /",
        " /-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/ /",
        "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~",
        "\033[0m",
    ]

    limpar_tela_animacao()

    for linha in linhas_desenho:
        print(linha)
        time.sleep(0.1)

    time.sleep(1)

    limpar_tela_animacao()

    for count, linha in enumerate(linhas_desenho):
        if count >= 10:
            print(linha)

    time.sleep(1)

    for count, linha in enumerate(linhas_desenho):
        if count >= 10:
            print(linha)


def emissao_zeresima(tot_c1, tot_c2, tot_c3, tot_c4, tot_c5, tot_c6,
                     tot_em_branco, tot_nulo):
    limpar_tela()
    print("\033[0;36m", end="")
    imprimir_cabecalho()

    print("\033[0;36m                   ZERÉSIMA")
    print("==================================================")

    print(f"José das Couves.......: {tot_c1} votos", end="")
    print(f"\nMaria Gasolina........: {tot_c2} votos", end="")
    print(f"\nLuiz Careca...........: {tot_c3} votos", end="")
    print(f"\nSandra Rosa Madalena..: {tot_c4} votos", end="")
    print(f"\nJoão de Barro.........: {tot_c5} votos", end="")
    print(f"\nMargarida Flores......: {tot_c6} votos", end="")
    print(f"\nVotos em Branco.......: {tot_em_branco} votos", end="")
    print(f"\nVotos Nulos...........: {tot_nulo} votos", end="")

    print("\n==================================================\033[0m")
    print("\n\nPor favor, aguarde 10 segundos para o início da VOTAÇÃO.")

    cronometro_zeresima()


def main():
    i_voto = 0

    i_tot_candidato1 = 0
    i_tot_candidato2 = 0
    i_tot_candidato3 = 0
    i_tot_candidato4 = 0
    i_tot_candidato5 = 0
    i_tot_candidato6 = 0
    i_tot_em_branco  = 0
    i_tot_nulo       = 0

    i_tot_votos = 0
    i_opcao_invalida = 0

    i_perc_candidato1 = 0.0
    i_perc_candidato2 = 0.0
    i_perc_candidato3 = 0.0
    i_perc_candidato4 = 0.0
    i_perc_candidato5 = 0.0
    i_perc_candidato6 = 0.0
    i_perc_em_branco  = 0.0
    i_perc_nulo       = 0.0

    confirmacao = ""

    token_acesso_correto = 197252

    try:
        entrada_token = input("Digite o Token de liberação da Urna...: ")
        token_acesso = int(entrada_token)
    except ValueError:
        token_acesso = -1

    if token_acesso == token_acesso_correto:

        limpar_tela()
        print("\033[0;33m==================================================")
        print("Por favor aguarde, liberando acesso...")
        print("==================================================")
        print("\033[0;36m", end="")
        cronometro_zeresima()

        emissao_zeresima(
            i_tot_candidato1, i_tot_candidato2, i_tot_candidato3,
            i_tot_candidato4, i_tot_candidato5, i_tot_candidato6,
            i_tot_em_branco, i_tot_nulo
        )

        while True:

            limpar_tela()
            imprimir_cabecalho()
            imprimir_candidatos()

            try:
                entrada_voto = input("\033[0;36mDigite o número do candidato desejado ->\033[0m ")
                i_voto = int(entrada_voto)
            except ValueError:
                i_voto = 0

            if i_voto == -5:
                break

            if i_voto < 1 or i_voto > 8:

                i_opcao_invalida = 1
                limpar_tela()
                print("\n\nOpção inválida. Por favor, escolha um número de 1 a 8.")
                cronometro()

            else:

                imprimir_confirmacao(i_voto)

                confirmacao = input("Confirma (S/N)? ")
                confirmacao = confirmacao[0] if confirmacao else ""

                if confirmacao in ('S', 's'):

                    if i_voto == 1:
                        i_opcao_invalida = 0
                        i_tot_candidato1 += 1
                    elif i_voto == 2:
                        i_opcao_invalida = 0
                        i_tot_candidato2 += 1
                    elif i_voto == 3:
                        i_opcao_invalida = 0
                        i_tot_candidato3 += 1
                    elif i_voto == 4:
                        i_opcao_invalida = 0
                        i_tot_candidato4 += 1
                    elif i_voto == 5:
                        i_opcao_invalida = 0
                        i_tot_candidato5 += 1
                    elif i_voto == 6:
                        i_opcao_invalida = 0
                        i_tot_candidato6 += 1
                    elif i_voto == 7:
                        i_opcao_invalida = 0
                        i_tot_em_branco += 1
                    elif i_voto == 8:
                        i_opcao_invalida = 0
                        i_tot_nulo += 1

                    if i_opcao_invalida == 0:
                        animacao()
                    else:
                        cronometro()
                        continue

                elif confirmacao in ('N', 'n'):
                    continue

        i_tot_votos = 0
        i_perc_candidato1 = 0.0

        i_tot_votos = (
            i_tot_candidato1 + i_tot_candidato2 + i_tot_candidato3 +
            i_tot_candidato4 + i_tot_candidato5 + i_tot_candidato6 +
            i_tot_em_branco  + i_tot_nulo
        )

        if i_tot_votos > 0:
            i_perc_candidato1 = (i_tot_candidato1 / i_tot_votos) * 100
            i_perc_candidato2 = (i_tot_candidato2 / i_tot_votos) * 100
            i_perc_candidato3 = (i_tot_candidato3 / i_tot_votos) * 100
            i_perc_candidato4 = (i_tot_candidato4 / i_tot_votos) * 100
            i_perc_candidato5 = (i_tot_candidato5 / i_tot_votos) * 100
            i_perc_candidato6 = (i_tot_candidato6 / i_tot_votos) * 100
            i_perc_em_branco  = (i_tot_em_branco  / i_tot_votos) * 100
            i_perc_nulo       = (i_tot_nulo        / i_tot_votos) * 100

        limpar_tela()
        print("\033[0;36m", end="")
        imprimir_cabecalho()

        print("\033[0;36m              BOLETIM DE URNA")
        print("==================================================")

        print(f"Total de votos........: {i_tot_votos} ")
        print("==================================================")

        print(f"José das Couves.......: {i_tot_candidato1} votos", end="")
        print(f" ==> (%%) {i_perc_candidato1:.2f}")

        print(f"Maria Gasolina........: {i_tot_candidato2} votos", end="")
        print(f" ==> (%%) {i_perc_candidato2:.2f}")

        print(f"Luiz Careca...........: {i_tot_candidato3} votos", end="")
        print(f" ==> (%%) {i_perc_candidato3:.2f}")

        print(f"Sandra Rosa Madalena..: {i_tot_candidato4} votos", end="")
        print(f" ==> (%%) {i_perc_candidato4:.2f}")

        print(f"João de Barro.........: {i_tot_candidato5} votos", end="")
        print(f" ==> (%%) {i_perc_candidato5:.2f}")

        print(f"Margarida Flores......: {i_tot_candidato6} votos", end="")
        print(f" ==> (%%) {i_perc_candidato6:.2f}")

        print(f"Votos em Branco.......: {i_tot_em_branco} votos", end="")
        print(f" ==> (%%) {i_perc_em_branco:.2f}")

        print(f"Votos Nulos...........: {i_tot_nulo} votos", end="")
        print(f" ==> (%%) {i_perc_nulo:.2f}")

        print("==================================================\033[0m")

        print("\n\nPressione qualquer tecla para encerrar o sistema.")
        input()

        return 0

    else:
        limpar_tela()
        print("\033[0;33m==================================================")
        print("Token incorreto, verifique...")
        print("==================================================")
        print("\033[0;36m", end="")
        cronometro_zeresima()


if __name__ == "__main__":
    main()
