# Entornos virtuales en Python: comandos esenciales

Un entorno virtual es una carpeta aislada con su propio Python y sus propias librerías. Sirve para que cada proyecto tenga sus dependencias sin chocar con otros.

| Comando | Para qué sirve |
|---|---|
| `python -m venv .venv` | Crea el entorno virtual en la carpeta `.venv` |
| `source .venv/bin/activate` | Activa el entorno (Linux / macOS / WSL) |
| `.venv\Scripts\Activate.ps1` | Activa el entorno (Windows PowerShell) |
| `.venv\Scripts\activate.bat` | Activa el entorno (Windows CMD) |
| `deactivate` | Sale del entorno |
| `pip install <paquete>` | Instala una librería dentro del entorno |
| `pip install <paquete>==1.2.3` | Instala una versión concreta |
| `pip uninstall <paquete>` | Desinstala una librería |
| `pip list` | Muestra las librerías instaladas |
| `pip freeze > requirements.txt` | Guarda las librerías y versiones en un archivo |
| `pip install -r requirements.txt` | Reinstala todas las librerías de ese archivo (reproduce el entorno) |
| `which pip` / `where pip` | Comprueba que `pip` pertenece al entorno |

## Para GitHub

Añade esto a tu `.gitignore` para no subir el entorno ni secretos:

```gitignore
.venv/
__pycache__/
.env
```

Se sube `requirements.txt`, no la carpeta `.venv`.

## Flujo típico

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
```