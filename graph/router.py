
def choose_agent(question: str) -> str:
    question = question.lower()

    if "résume" in question or "resumer" in question or "résumer" in question:
        return "summarizer"

    elif (
        "calcule" in question
        or "combien font" in question
        or "additionne" in question
        or "multiplie" in question
    ):
        return "calculator"

    else:
        return "teacher"
