"Jerarquía de estudiantes con herencia, abstracción y polimorfismo."
from abc import ABC, abstractmethod

from config import APPROVAL_GRADE, IN_PERSON_WEIGHTS, REMOTE_WEIGHTS
from models.evaluation import Evaluation

class Student(ABC):
    def __init__(self, student_id: str, name: str):
        self.student_id = student_id
        self.name = name
        self.exams: list[Evaluation] = []
        self.practices: list[Evaluation] = []

    # -------- registro --------
    def add_exam(self, evaluation: Evaluation) -> None:
        self.exams.append(evaluation)

    def add_practice(self, evaluation: Evaluation) -> None:
        self.practices.append(evaluation)

    # -------- utilidades --------
    def _average(self, evaluations: list[Evaluation]) -> float:
        if not evaluations:
            return 0.0
        return sum(e.score for e in evaluations) / len(evaluations)

    # -------- contrato abstracto --------
    @abstractmethod
    def calculate_final_grade(self) -> float:
        """Calcula la nota final según la modalidad."""
        ...

    @abstractmethod
    def display_info(self) -> str:
        """Devuelve una línea con los datos del estudiante."""
        ...

    @property
    @abstractmethod
    def modality(self) -> str:
        """Nombre de la modalidad (Presencial / A distancia)."""
        ...

    # -------- lógica común --------
    def is_approved(self) -> bool:
        return self.calculate_final_grade() >= APPROVAL_GRADE

    def detailed_report(self) -> str:
        lines = [self.display_info()]
        if self.exams:
            lines.append("      Exámenes:")
            lines.extend(f"        - {e}" for e in self.exams)
        if self.practices:
            lines.append("      Prácticas:")
            lines.extend(f"        - {p}" for p in self.practices)
        return "\n".join(lines)


class InPersonStudent(Student):
    """Estudiante presencial: 60% exámenes + 40% prácticas."""

    @property
    def modality(self) -> str:
        return "Presencial"

    def calculate_final_grade(self) -> float:
        return (
            self._average(self.exams)     * IN_PERSON_WEIGHTS["exams"]
            + self._average(self.practices) * IN_PERSON_WEIGHTS["practices"]
        )

    def display_info(self) -> str:
        estado = "APROBADO" if self.is_approved() else "REPROBADO"
        return (
            f"[PRESENCIAL]  ID: {self.student_id:<8} | "
            f"Nombre: {self.name:<25} | "
            f"Nota: {self.calculate_final_grade():6.2f} | {estado}"
        )


class RemoteStudent(Student):
    """Estudiante a distancia: 50% exámenes + 50% prácticas."""

    @property
    def modality(self) -> str:
        return "A distancia"

    def calculate_final_grade(self) -> float:
        return (
            self._average(self.exams)     * REMOTE_WEIGHTS["exams"]
            + self._average(self.practices) * REMOTE_WEIGHTS["practices"]
        )

    def display_info(self) -> str:
        estado = "APROBADO" if self.is_approved() else "REPROBADO"
        return (
            f"[A DISTANCIA] ID: {self.student_id:<8} | "
            f"Nombre: {self.name:<25} | "
            f"Nota: {self.calculate_final_grade():6.2f} | {estado}"
        )