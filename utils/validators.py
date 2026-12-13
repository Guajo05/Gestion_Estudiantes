"""Validación y entrada de datos por teclado."""

from config import MIN_SCORE, MAX_SCORE

def input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠  El valor no puede estar vacío.")


def input_int(prompt: str, min_val: int | None = None,
              max_val: int | None = None) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"  ⚠  Debe ser >= {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"  ⚠  Debe ser <= {max_val}.")
                continue
            return value
        except ValueError:
            print("  ⚠  Ingrese un número entero válido.")


def input_float(prompt: str, min_val: float = MIN_SCORE,
                max_val: float = MAX_SCORE) -> float:
    while True:
        try:
            value = float(input(prompt).strip())
            if not (min_val <= value <= max_val):
                print(f"  ⚠  Debe estar entre {min_val} y {max_val}.")
                continue
            return value
        except ValueError:
            print("  ⚠  Ingrese un número válido.")