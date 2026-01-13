from datetime import datetime
from zoneinfo import ZoneInfo
from palavras2 import Pf
import math
import time

epoch_base = 1765681200 # Testando novo epoch, o antigo:1765670400 virava o dia 21h 
segundos_dia = 86400
epoch = time.time()
epoch_amanha = epoch + segundos_dia


def conversor_data(epoch):
    dt_brasil = datetime.fromtimestamp(epoch, tz=ZoneInfo("America/Sao_Paulo")) #transforma o epox em data
    data = dt_brasil.strftime("%d/%m/%Y") # converte a data para o padrão brasileiro

    return data


# Função que pega o índice do dia de hoje
def dia_hoje():
    segundos_passados = epoch - epoch_base # Segundos passados desde o dia do reinício da lista
    dias = math.floor(segundos_passados/segundos_dia) # Convertendo os segundos passados em dias e arredondando para baixo
    
    return dias

#função que pega o dia de amanhã
def indice_amanha():
    return dia_hoje() + 1

#função que retonar a palavra e torna a lista circular
def palavra_do_dia(dias):
    posicao_palavra = dias % len(Pf) # Caso o dia ultrapasse o limite de palavra das lista, ele retonar ao começo.

    return Pf[posicao_palavra]



if __name__ == "__main__":
    
    print("RESPOSTAS DO JOGO TERMO")

    while True:
        print("Escolha a opção desejada")
        print(f"1 - PALAVRA DO DIA DE HOJE ({conversor_data(epoch)})")
        print(f"2 - PALAVRA DE AMANHÃ ({conversor_data(epoch_amanha)})")
        print("3 - SAIR")
        escolha = input("Escolha: ")

        if escolha == '1':
            palavra = palavra_do_dia(dia_hoje())
            print(f"A palavra do dia de hoje é: {palavra}")

        elif escolha == '2':
            palavra = palavra_do_dia(indice_amanha())
            print(f"A palavra de amanhã é: {palavra}")

        elif escolha == '3':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")       