
import random 
from time import sleep
from random import choice

nome_jogador = str(input("Informe seu nome: "))
jogador1 = str(input('Qual você escolhe? '))

pc = ['tesoura', 'pedra', 'papel']
jogada_pc = random.choice(pc)

win_jogador1 = False
win_maquina = False
armazena_jogador = ""

print(f'Processando...')
sleep(1)

if jogador1 == 'pedra' and jogada_pc == 'tesoura':
    win_jogador1 = True
    armazena_jogador = nome_jogador 
elif jogador1 == 'tesoura' and jogada_pc == 'papel':
    win_jogador1 = True
    armazena_jogador = nome_jogador
elif jogador1 == 'papel' and jogada_pc == 'pedra':
    win_jogador1 = True
    armazena_jogador = nome_jogador
elif jogada_pc == 'pedra' and jogador1 == 'tesoura':
    win_maquina = True
elif jogada_pc == 'tesoura' and jogador1 == 'papel':
    win_maquina = True
elif jogada_pc == 'papel' and jogador1 == 'pedra':
    win_maquina = True
else:
    print(f'Empate os dois escolheram o mesmo símbolo. | {jogada_pc} x {jogador1}')


if win_jogador1 and win_maquina == False:
    print(f'O jogador {armazena_jogador} venceu ...')
if win_maquina and win_jogador1 == False:
    print(f'A máquina venceu..')