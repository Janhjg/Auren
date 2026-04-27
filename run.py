import sys
import os

# Agregamos el directorio actual al path para que Python encuentre el paquete 'Game'
sys.path.append(os.getcwd())

try:
    from Game.run_console import run_console_monitor
except ImportError as e:
    print(f"Error al importar el motor de Auren: {e}")
    sys.exit(1)

if __name__ == "__main__":
    print("Iniciando Monitor Visual de Auren...")
    run_console_monitor()
