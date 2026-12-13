"Paquete de modelos del dominio."

from .operation_results import OperationResult
from .evaluation import Evaluation
from .student import Student, InPersonStudent, RemoteStudent
from .group import Group
from .subject import Subject
from .teacher import Teacher

__all__ = [
    "OperationResult", "Evaluation",
    "Student", "InPersonStudent", "RemoteStudent",
    "Group", "Subject", "Teacher",
]