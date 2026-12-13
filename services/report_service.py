"""Servicios de reportes y cálculos agregados."""
from models import OperationResult, Group, Subject

class ReportService:
    @staticmethod
    def list_students(group: Group) -> OperationResult:
        if not group.students:
            return OperationResult(
                f"El grupo '{group.name}' no tiene estudiantes registrados.",
                False,
            )
        return OperationResult(
            f"Listado de estudiantes del grupo '{group.name}'.",
            True,
            group.students,
        )

    @staticmethod
    def group_approval_percentage(group: Group) -> OperationResult:
        if not group.students:
            return OperationResult(
                f"El grupo '{group.name}' no tiene estudiantes.", False
            )
        total = len(group.students)
        approved = group.count_approved()
        pct = (approved / total) * 100
        return OperationResult(
            f"Grupo {group.name}: {approved}/{total} aprobados ({pct:.2f}%).",
            True,
            {
                "group": group.name,
                "approved": approved,
                "total": total,
                "percentage": pct,
            },
        )

    @staticmethod
    def subject_approval_report(subject: Subject) -> OperationResult:
        if not subject.groups:
            return OperationResult(
                f"La asignatura '{subject.name}' no tiene grupos.", False
            )
        results = []
        for group in subject.groups:
            r = ReportService.group_approval_percentage(group)
            if r.success:
                results.append(r.data)
        return OperationResult(
            f"Reporte de aprobación de la asignatura '{subject.name}'.",
            True,
            {"subject": subject, "groups": results},
        )