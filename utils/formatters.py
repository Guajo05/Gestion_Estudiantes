"""Utilidades de formato para la consola."""
LINE = "=" * 60
THIN_LINE = "-" * 78

def header(title: str) -> str:
    return f"\n{LINE}\n  {title}\n{LINE}"

def sub_header(title: str) -> str:
    return f"\n--- {title} ---"