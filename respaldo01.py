import os
import shutil
from datetime import datetime
from tkinter import filedialog, Tk

def seleccionar_carpeta_origen():
    Tk().withdraw()
    return filedialog.askdirectory(title="Selecciona tu carpeta de proyecto")

def crear_carpeta_respaldo():
    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M")
    carpeta_respaldo = os.path.expanduser(f"~/Respaldo_Entorno_{fecha}")
    os.makedirs(carpeta_respaldo, exist_ok=True)
    return carpeta_respaldo

def copiar_entorno_virtual(origen, destino):
    posibles = ["venv", ".venv", "env", ".env"]
    for nombre in posibles:
        ruta_env = os.path.join(origen, nombre)
        if os.path.isdir(ruta_env):
            destino_env = os.path.join(destino, f"EntornoRespaldo_{nombre}")
            print(f"💾 Copiando entorno virtual: {nombre}")
            shutil.copytree(ruta_env, destino_env, dirs_exist_ok=True)

def ejecutar_respaldo_entorno():
    origen = seleccionar_carpeta_origen()
    destino = crear_carpeta_respaldo()
    copiar_entorno_virtual(origen, destino)
    print(f"✅ Entorno virtual respaldado en: {destino}")

if __name__ == "__main__":
    ejecutar_respaldo_entorno()
