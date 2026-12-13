"""Acciones individuales invocables desde el menú."""

from models import (
    Teacher, Subject, Group,
    InPersonStudent, RemoteStudent, Evaluation,
)
from services import ReportService, SampleDataService
from ui.console import pick_subject, pick_group, print_result
from utils.validators import input_non_empty, input_int, input_float
from utils.formatters import THIN_LINE


def action_add_subject(teacher: Teacher) -> None:
    print("\n--- AGREGAR ASIGNATURA ---")
    code = input_non_empty("  Código: ").upper()
    name = input_non_empty("  Nombre: ")
    print_result(teacher.add_subject(Subject(code, name)))


def action_add_group(teacher: Teacher) -> None:
    print("\n--- AGREGAR GRUPO ---")
    subject = pick_subject(teacher)
    if subject is None:
        return
    name = input_non_empty("  Nombre del nuevo grupo: ")
    print_result(subject.add_group(Group(name)))


def action_add_student(teacher: Teacher) -> None:
    print("\n--- AGREGAR ESTUDIANTE ---")
    subject = pick_subject(teacher)
    if subject is None:
        return
    group = pick_group(subject)
    if group is None:
        return

    student_id = input_non_empty("  ID del estudiante: ")
    name = input_non_empty("  Nombre completo: ")

    print("  Modalidad:")
    print("    1. Presencial")
    print("    2. A distancia")
    modality = input_int("  Opción: ", 1, 2)

    student = (
        InPersonStudent(student_id, name)
        if modality == 1
        else RemoteStudent(student_id, name)
    )
    print_result(group.add_student(student))


def action_register_grade(teacher: Teacher) -> None:
    print("\n--- REGISTRAR CALIFICACIÓN ---")
    subject = pick_subject(teacher)
    if subject is None:
        return
    group = pick_group(subject)
    if group is None:
        return
    if not group.students:
        print("  ⚠  El grupo no tiene estudiantes.")
        return

    print("\n  Estudiantes del grupo:")
    for s in group.students:
        print(f"    - {s.student_id}  ({s.name})")

    student_id = input_non_empty("  ID del estudiante: ")
    if group.find_student(student_id) is None:
        print(f"  ⚠  No existe el estudiante con ID '{student_id}'.")
        return

    print("  Tipo de evaluación:")
    print("    1. Examen")
    print("    2. Práctica")
    tipo = input_int("  Opción: ", 1, 2)

    eval_name = input_non_empty("  Nombre de la evaluación: ")
    score = input_float("  Calificación (0-100): ")

    result = group.register_grade(
        student_id, Evaluation(eval_name, score), is_exam=(tipo == 1)
    )
    print_result(result)


def action_list_grades(teacher: Teacher) -> None:
    print("\n--- LISTADO DE CALIFICACIONES POR GRUPO ---")
    subject = pick_subject(teacher)
    if subject is None:
        return
    group = pick_group(subject)
    if group is None:
        return

    result = ReportService.list_students(group)
    print_result(result)
    if not result.success:
        return

    print("\n  " + THIN_LINE)
    for student in result.data:
        print(student.detailed_report())
        print("  " + THIN_LINE)


def action_approval_percentage(teacher: Teacher) -> None:
    print("\n--- PORCENTAJE DE APROBADOS POR GRUPO ---")
    subject = pick_subject(teacher)
    if subject is None:
        return
    if not subject.groups:
        print("  ⚠  La asignatura no tiene grupos.")
        return

    result = ReportService.subject_approval_report(subject)
    if not result.success:
        print_result(result)
        return

    print(f"\n  Asignatura: [{subject.code}] {subject.name}")
    print("  " + "-" * 60)
    for item in result.data["groups"]:
        print(
            f"  Grupo {item['group']:<10} | "
            f"Aprobados: {item['approved']}/{item['total']} | "
            f"Porcentaje: {item['percentage']:5.2f} %"
        )
    print("  " + "-" * 60)


def action_load_sample_data(teacher: Teacher) -> None:
    SampleDataService.load(teacher)
    print("  ✔  Datos de ejemplo cargados con éxito.")