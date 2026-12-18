import os
import platform
import time
import keyboard

URL_YOUTUBE = "https://www.youtube.com"
COOLDOWN = 2.0
ultimo_acionamento = 0.0

def abrir_youtube():
    global ultimo_acionamento
    agora = time.monotonic()
    if agora - ultimo_acionamento < COOLDOWN:
        return
    ultimo_acionamento = agora

    print("Atalho Y + T detectado! Abrindo o YouTube...")
    sistema = platform.system()

    if sistema == "Windows":
        os.startfile(URL_YOUTUBE)
    elif sistema == "Darwin":
        os.system(f'open "{URL_YOUTUBE}"')
    else:
        os.system(f'xdg-open "{URL_YOUTUBE}"')

keyboard.add_hotkey("y+t", abrir_youtube)

print("Programa rodando! Pressione 'Y + T' para abrir o YouTube.")
print("Pressione 'ESC' para encerrar.")
keyboard.wait("esc")
