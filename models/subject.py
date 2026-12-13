"""Asignatura que imparte un docente."""
from models.operation_results import OperationResult
from models.group import Group

class Subject:
    def __init__(self, code: str, name: str):
        self.code = code
        self.name = name
        self.groups: list[Group] = []

    def add_group(self, group: Group) -> OperationResult:
        if any(g.name.lower() == group.name.lower() for g in self.groups):
            return OperationResult(
                f"Ya existe el grupo '{group.name}' en la asignatura {self.name}.",
                False,
            )
        self.groups.append(group)
        return OperationResult(
            f"Grupo '{group.name}' agregado a la asignatura '{self.name}'.",
            True,
            group,
        )

    def find_group(self, name: str) -> Group | None:
        return next(
            (g for g in self.groups if g.name.lower() == name.lower()), None
        )