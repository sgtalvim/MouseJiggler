import pyautogui
import time
import random

pyautogui.FAILSAFE = False

def mover_mouse() -> None:
    """
    Move o mouse de um lado para o outro
    entre duas coordenadas.
    """
    max_movimentos = random.randint(4, 9)
    
    for _ in range(max_movimentos):
        coords = get_random_coords()
        pyautogui.moveTo(
            x=coords[0], 
            y=coords[1],
            duration=5
        )
        time.sleep(10)
    

def _coordenada(limite: int) -> int:
    """
    Escolhe uma coordenada válida, tolerando telas muito pequenas
    ou sem display (onde o tamanho pode vir zerado).
    """
    if limite < 300:
        return max(0, limite // 2)
    return random.randint(100, limite - 200)


def get_random_coords() -> list:
    """
    Retorna uma lista de coordenadas
    no formato [x=1980, y=1080]
    """
    screen = pyautogui.size()
    return [_coordenada(int(screen[0])), _coordenada(int(screen[1]))]


if __name__ == "__main__":
    """
    Informa o comando para encerrar
    a execução e sair
    """
    print('Aperte Ctrl-C para sair.')
    try:
        while True:
            mover_mouse()
    except KeyboardInterrupt:
        print("\n")

# métodos do PyAutoGUI utilizados:
# .size() Retorna a largura e a altura da resolução atual da tela.
# .moveTo(x, y, duration)Move o cursor do mouse para as coordenadas XY ao longo de um determinado período de tempo, em segundos.