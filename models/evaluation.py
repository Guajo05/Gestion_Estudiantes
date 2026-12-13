"""Representa una calificación individual (examen o práctica)."""

from config import MIN_SCORE, MAX_SCORE

class Evaluation:
    def __init__(self, name: str, score: float):
        if not MIN_SCORE <= score <= MAX_SCORE:
            raise ValueError(
                f"La calificación debe estar entre {MIN_SCORE} y {MAX_SCORE}."
            )
        self.name = name
        self.score = score

    def __str__(self) -> str:
        return f"{self.name}: {self.score:.2f}"

    def __repr__(self) -> str:
        return f"Evaluation(name={self.name!r}, score={self.score})"