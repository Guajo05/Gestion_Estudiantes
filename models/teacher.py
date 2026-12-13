"""Docente que imparte una o más asignaturas."""
from models.operation_results import OperationResult
from models.subject import Subject

class Teacher:
    def __init__(self, name: str):
        self.name = name
        self.subjects: list[Subject] = []

    def add_subject(self, subject: Subject) -> OperationResult:
        if any(s.code.lower() == subject.code.lower() for s in self.subjects):
            return OperationResult(
                f"Ya existe una asignatura con código '{subject.code}'.", False
            )
        self.subjects.append(subject)
        return OperationResult(
            f"Asignatura '{subject.name}' agregada al docente {self.name}.",
            True,
            subject,
        )

    def find_subject(self, code: str) -> Subject | None:
        return next(
            (s for s in self.subjects if s.code.lower() == code.lower()), None
        )