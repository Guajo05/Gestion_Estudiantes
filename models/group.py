"""Grupo de estudiantes dentro de una asignatura."""
from models.operation_results import OperationResult
from models.student import Student
from models.evaluation import Evaluation

class Group:
    def __init__(self, name: str):
        self.name = name
        self.students: list[Student] = []

    def add_student(self, student: Student) -> OperationResult:
        if any(s.student_id == student.student_id for s in self.students):
            return OperationResult(
                f"Ya existe un estudiante con ID '{student.student_id}' "
                f"en el grupo {self.name}.",
                False,
            )
        self.students.append(student)
        return OperationResult(
            f"Estudiante '{student.name}' agregado al grupo '{self.name}'.",
            True,
            student,
        )

    def find_student(self, student_id: str) -> Student | None:
        return next((s for s in self.students if s.student_id == student_id), None)

    def register_grade(
        self, student_id: str, evaluation: Evaluation, is_exam: bool
    ) -> OperationResult:
        student = self.find_student(student_id)
        if student is None:
            return OperationResult(
                f"No se encontró un estudiante con ID '{student_id}' "
                f"en el grupo {self.name}.",
                False,
            )
        if is_exam:
            student.add_exam(evaluation)
            kind = "examen"
        else:
            student.add_practice(evaluation)
            kind = "práctica"
        return OperationResult(
            f"Calificación de {kind} '{evaluation.name}' "
            f"registrada a {student.name}.",
            True,
            student,
        )

    def count_approved(self) -> int:
        return sum(1 for s in self.students if s.is_approved())

    def __len__(self) -> int:
        return len(self.students)