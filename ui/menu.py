"""Menú principal de la aplicación."""

from config import APP_NAME, APP_VERSION
from models import Teacher
from ui.actions import (
    action_add_subject, action_add_group, action_add_student,
    action_register_grade, action_list_grades, action_approval_percentage,
    action_load_sample_data,
)
from utils.validators import input_non_empty, input_int


MENU_OPTIONS = {
    1: ("Agregar asignatura",                        action_add_subject),
    2: ("Agregar grupo a una asignatura",            action_add_group),
    3: ("Agregar estudiante a un grupo",             action_add_student),
    4: ("Registrar calificación",                    action_register_grade),
    5: ("Mostrar listado de calificaciones por grupo", action_list_grades),
    6: ("Calcular porcentaje de aprobados por grupo",  action_approval_percentage),
    7: ("Cargar datos de ejemplo",                   action_load_sample_data),
}


def _print_menu() -> None:
    print("\n" + "=" * 60)
    print("  MENÚ PRINCIPAL")
    print("=" * 60)
    for key, (label, _) in MENU_OPTIONS.items():
        print(f"  {key}. {label}")
    print("  0. Salir")
    print("=" * 60)


def run_menu() -> None:
    print("=" * 60)
    print(f"  {APP_NAME}")
    print(f"  Versión {APP_VERSION}")
    print("=" * 60)

    teacher_name = input_non_empty("  Nombre del docente: ")
    teacher = Teacher(teacher_name)
    print(f"\n  Bienvenido(a), {teacher.name}.\n")

    while True:
        _print_menu()
        option = input_int("  Seleccione una opción: ", 0, max(MENU_OPTIONS))

        if option == 0:
            print("\n  ¡Hasta luego!\n")
            break

        _, action = MENU_OPTIONS[option]
        action(teacher)