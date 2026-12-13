"""Componentes compartidos de la interfaz de consola."""
from models import Teacher, Subject, Group, OperationResult
from utils.validators import input_non_empty

def print_result(result: OperationResult) -> None:
    print("  " + str(result))


def pick_subject(teacher: Teacher) -> Subject | None:
    if not teacher.subjects:
        print("  ⚠  Primero debe registrar al menos una asignatura.")
        return None
    print("\n  Asignaturas disponibles:")
    for i, s in enumerate(teacher.subjects, 1):
        print(f"    {i}. [{s.code}] {s.name}")
    code = input_non_empty("  Código de la asignatura: ")
    subject = teacher.find_subject(code)
    if subject is None:
        print(f"  ⚠  No existe la asignatura con código '{code}'.")
    return subject


def pick_group(subject: Subject) -> Group | None:
    if not subject.groups:
        print("  ⚠  La asignatura no tiene grupos registrados.")
        return None
    print("\n  Grupos disponibles:")
    for i, g in enumerate(subject.groups, 1):
        print(f"    {i}. {g.name} ({len(g)} estudiantes)")
    name = input_non_empty("  Nombre del grupo: ")
    group = subject.find_group(name)
    if group is None:
        print(f"  ⚠  No existe el grupo '{name}'.")
    return group