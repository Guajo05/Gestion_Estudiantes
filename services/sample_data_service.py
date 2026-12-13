"""Carga de datos de ejemplo para demostración."""

from models import (
    Teacher, Subject, Group,
    InPersonStudent, RemoteStudent, Evaluation,
)

class SampleDataService:
    """Genera un escenario completo de prueba."""

    @staticmethod
    def load(teacher: Teacher) -> None:
        # ---------- POO-101 ----------
        poo = Subject("POO-101", "Programación Orientada a Objetos")
        group_a = Group("A")
        group_b = Group("B")

        ana = InPersonStudent("2024-001", "Ana Pérez")
        ana.add_exam(Evaluation("Examen 1", 85))
        ana.add_exam(Evaluation("Examen 2", 90))
        ana.add_practice(Evaluation("Práctica 1", 95))

        luis = InPersonStudent("2024-002", "Luis Gómez")
        luis.add_exam(Evaluation("Examen 1", 55))
        luis.add_practice(Evaluation("Práctica 1", 60))

        marta = RemoteStudent("2024-003", "Marta Díaz")
        marta.add_exam(Evaluation("Examen 1", 75))
        marta.add_practice(Evaluation("Práctica 1", 80))

        group_a.add_student(ana)
        group_a.add_student(luis)
        group_a.add_student(marta)

        carlos = InPersonStudent("2024-004", "Carlos Ruiz")
        carlos.add_exam(Evaluation("Examen 1", 70))
        carlos.add_practice(Evaluation("Práctica 1", 65))

        elena = RemoteStudent("2024-005", "Elena Mora")
        elena.add_exam(Evaluation("Examen 1", 60))
        elena.add_practice(Evaluation("Práctica 1", 50))

        group_b.add_student(carlos)
        group_b.add_student(elena)

        poo.add_group(group_a)
        poo.add_group(group_b)

        # ---------- BD-201 ----------
        bd = Subject("BD-201", "Base de Datos")
        group_x = Group("X")
        sofia = InPersonStudent("2024-006", "Sofía Vargas")
        sofia.add_exam(Evaluation("Examen 1", 92))
        sofia.add_practice(Evaluation("Práctica 1", 88))
        group_x.add_student(sofia)
        bd.add_group(group_x)

        # ---------- registrar en el docente ----------
        teacher.add_subject(poo)
        teacher.add_subject(bd)