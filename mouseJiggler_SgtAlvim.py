import pyautogui
import time
import random
import sys

pyautogui.FAILSAFE = False

def mover_mouse() -> None:
    """
    Move o mouse de um lado para o outro
    entre duas coordenadas.
    """
    max_movimentos = random.randint(4, 9)
    
    for _ in range(1, max_movimentos):
        coords = get_random_coords()
        pyautogui.moveTo(
            x=coords[0], 
            y=coords[1],
            duration=5
        )
        time.sleep(10)
    

def get_random_coords() -> []:
    """
    Retorna uma lista de coordenadas
    no formato [x=1980, y=1080]
    """
    screen = pyautogui.size()
    width = screen[0]
    height = screen[1]
    
    return [
        random.randint(100, width - 200),
        random.randint(100, height - 200)
    ]


if __name__ == "__main__":
    """
    Informa o comando para encerrar
    a execução e sair
    """
    print('Aperte Ctrl-C para sair.')
    try:
        while True:
            mover_mouse()
            sys.stdout.flush()
    except KeyboardInterrupt:
        print("\n")

# métodos do PyAutoGUI utilizados:
# .size() Retorna a largura e a altura da resolução atual da tela.
# .moveTo(x, y, duration)Move o cursor do mouse para as coordenadas XY ao longo de um determinado período de tempo, em segundos.