import os
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

labirinto = [
    "#########",
    "#P      #",
    "# ### # #",
    "# #   # #",
    "# # ### #",
    "#   #   #",
    "##### #E#",
    "#########",
]

player_pos = [1, 1]

def print_labirinto():
    clear_screen()
    for y, linha in enumerate(labirinto):
        for x, char in enumerate(linha):
            if [y, x] == player_pos:
                sys.stdout.write("P")
            else:
                sys.stdout.write(char)
        sys.stdout.write("\n")

def mover(dy, dx):
    y, x = player_pos
    ny, nx = y + dy, x + dx
    if labirinto[ny][nx] in " E":  # Pode se mover para espaços vazios ou para a saída
        player_pos[:] = [ny, nx]
        return labirinto[ny][nx] == "E"
    return False

def jogo():
    while True:
        print_labirinto()
        movimento = input("Mover (WASD): ").strip().upper()
        if movimento == "W":
            if mover(-1, 0):
                break
        elif movimento == "S":
            if mover(1, 0):
                break
        elif movimento == "A":
            if mover(0, -1):
                break
        elif movimento == "D":
            if mover(0, 1):
                break
    
    print("Parabéns! Você encontrou a saída!")

if __name__ == "__main__":
    jogo()
