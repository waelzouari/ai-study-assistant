
from dotenv import load_dotenv

load_dotenv()

from graph.workflow import app


print("=== AI Study Assistant ===")
print("Tape 'quit' pour quitter.")

while True:
    question = input("\nVous : ").strip()

    if question.lower() == "quit":
        print("Au revoir !")
        break

    if not question:
        continue

    try:
        resultat = app.invoke({
            "question": question,
            "agent": "",
            "reponse": ""
        })

        print("\nAgent choisi :", resultat["agent"])
        print("Réponse :", resultat["reponse"])

    except Exception as erreur:
        print("Erreur :", erreur)
