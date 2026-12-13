"Modelo de respuesta uniforme para todas las operaciones."

class OperationResult:
    def __init__(self, message: str, success: bool, data=None):
        self.message = message
        self.success = success
        self.data = data

    def __str__(self) -> str:
        tag = "✔ OK" if self.success else "✘ ERROR"
        return f"[{tag}] {self.message}"

    def __repr__(self) -> str:
        return f"OperationResult(success={self.success}, message={self.message!r})"