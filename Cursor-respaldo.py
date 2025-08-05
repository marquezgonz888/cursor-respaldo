import os
import shutil
import subprocess
import requests
from datetime import datetime

def crear_respaldo(origen, destino_base):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    destino = os.path.join(destino_base, f"respaldo_{timestamp}")

    try:
        os.makedirs(destino, exist_ok=True)
        print(f"📁 Carpeta creada: {destino}")
        
        for nombre in os.listdir(origen):
            ruta_origen = os.path.join(origen, nombre)
            ruta_destino = os.path.join(destino, nombre)
            if os.path.isdir(ruta_origen):
                shutil.copytree(ruta_origen, ruta_destino)
            else:
                shutil.copy2(ruta_origen, ruta_destino)
        
        print("✅ Archivos copiados.")
        return destino

    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def crear_repositorio_si_no_existe(token, repo_name, usuario):
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json"
    }

    url_repo = f"https://api.github.com/repos/{usuario}/{repo_name}"
    respuesta = requests.get(url_repo, headers=headers)

    if respuesta.status_code == 200:
        print("📂 Repositorio ya existe en GitHub.")
    else:
        print("📦 Repositorio no existe, creando...")
        url_creacion = "https://api.github.com/user/repos"
        data = {
            "name": repo_name,
            "private": False
        }
        crear_res = requests.post(url_creacion, headers=headers, json=data)
        if crear_res.status_code == 201:
            print("✅ Repositorio creado exitosamente.")
        else:
            print(f"❌ Fallo al crear repositorio: {crear_res.json()}")

def crear_readme(destino):
    contenido = f"""# Respaldo automático

Este repositorio fue generado automáticamente el **{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}** como parte de un sistema de respaldo del proyecto local.

Incluye:
- Scripts originales del proyecto
- Archivos relevantes del entorno
- Configuración inicial de Git

> Backup generado por Copilot y Violeta 💜
"""
    ruta = os.path.join(destino, "README.md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    print("📘 README.md creado.")

def preparar_git(destino):
    os.chdir(destino)

    token_path = r"C:\Users\user\contador_palabras\Respaldo01_Token.txt"
    repo_name = "cursor-respaldo"
    usuario = "marquezgonz888"

    if os.path.exists(token_path):
        with open(token_path, "r") as f:
            token = f.read().strip()

        crear_repositorio_si_no_existe(token, repo_name, usuario)
        crear_readme(destino)

        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", "📦 Respaldo automático con README"], check=True)

        remote_url = f"https://{token}@github.com/{usuario}/{repo_name}.git"
        subprocess.run(["git", "remote", "add", "origin", remote_url])
        subprocess.run(["git", "branch", "-M", "main"])
        subprocess.run(["git", "push", "-u", "origin", "main"])
        print("🚀 Push realizado a GitHub.")
    else:
        print(f"⚠️ Token no encontrado en {token_path}")

# === Ejecutar respaldo completo ===

origen = r"C:\Users\user\contador_palabras"
destino_base = r"C:\Users\user\RespaldosGit"

destino_final = crear_respaldo(origen, destino_base)
if destino_final:
    preparar_git(destino_final)
