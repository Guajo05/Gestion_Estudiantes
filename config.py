"""Constantes globales del sistema."""

APP_NAME = "Sistema de Gestión de Estudiantes por Asignatura"
APP_VERSION = "1.0.0"

# Regla de aprobación
APPROVAL_GRADE = 70.0

# Pesos por modalidad (polimorfismo aplicado)
IN_PERSON_WEIGHTS = {"exams": 0.60, "practices": 0.40}
REMOTE_WEIGHTS   = {"exams": 0.50, "practices": 0.50}

# Rango válido de calificaciones
MIN_SCORE = 0.0
MAX_SCORE = 100.0