
from langchain.agents import create_agent

from tools.math_tools import additionner, multiplier

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

calculator = create_agent(
    model=llm,
    tools=[additionner, multiplier],
    system_prompt=(
        "Tu es un assistant de calcul. "
        "Utilise les outils Python pour effectuer "
        "les additions et les multiplications. "
        "Réponds en français et donne le résultat clairement."
    )
)


def calculator_agent(question: str) -> str:
    resultat = calculator.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return resultat["messages"][-1].content
