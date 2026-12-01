
from langchain_core.tools import tool


@tool
def additionner(a: float, b: float) -> float:
    """Additionne deux nombres."""
    return a + b


@tool
def multiplier(a: float, b: float) -> float:
    """Multiplie deux nombres."""
    return a * b
