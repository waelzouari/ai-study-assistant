
from langchain_core.messages import HumanMessage, SystemMessage


from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


def summarizer_agent(texte: str) -> str:
    messages = [
        SystemMessage(
            content=(
                "Tu es un assistant spécialisé dans "
                "le résumé de textes. "
                "Résume le texte fourni en 2 ou 3 phrases. "
                "Conserve uniquement les idées principales. "
                "Réponds en français."
            )
        ),
        HumanMessage(content=texte)
    ]

    reponse = llm.invoke(messages)

    return reponse.content
