"""Punto de entrada del sistema de gestión de estudiantes."""
from ui.menu import run_menu

if __name__ == "__main__":
    try:
        run_menu()
    except KeyboardInterrupt:
        print("\n\n  Programa interrumpido por el usuario. ¡Hasta luego!\n")