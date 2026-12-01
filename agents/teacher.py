
from langchain_core.messages import HumanMessage, SystemMessage

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


def teacher_agent(question: str) -> str:
    messages = [
        SystemMessage(
            content=(
                "Tu es un professeur pédagogique. "
                "Explique les concepts simplement, "
                "avec des exemples faciles à comprendre. "
                "Réponds toujours en français."
            )
        ),
        HumanMessage(content=question)
    ]

    reponse = llm.invoke(messages)

    return reponse.content
