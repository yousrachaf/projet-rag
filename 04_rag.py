"""JOUR 4 : le RAG complet : recherche -> prompt enrichi -> réponse avec sources.

Lancer :  python 04_rag.py
"""
from common import demander_au_llm
from recherche import chercher

SYSTEME = (
    "Tu réponds uniquement à partir des extraits fournis. "
    "Cite la source de chaque affirmation sous la forme [1], [2]... "
    "Si la réponse n'est pas dans les extraits, réponds exactement : "
    "\"Je ne sais pas d'après les documents fournis.\""
)


def construire_prompt(question, passages):
    extraits = "\n\n".join(f"[{i + 1}] ({p['titre']})\n{p['texte']}" for i, p in enumerate(passages))
    return f"Extraits :\n{extraits}\n\nQuestion : {question}"


def repondre(question, k=4):
    """Renvoie (réponse, passages utilisés)."""
    passages = chercher(question, k=k)
    prompt = construire_prompt(question, passages)
    reponse = demander_au_llm(prompt, systeme=SYSTEME)
    return reponse, passages


if __name__ == "__main__":
    print("Posez vos questions (Entrée vide pour quitter).")
    while True:
        question = input("\n> ").strip()
        if not question:
            break
        reponse, passages = repondre(question)
        print("\n" + reponse)
        print("\nSources :")
        for i, p in enumerate(passages):
            print(f"  [{i + 1}] {p['source']} (score {p['score']:.2f})")

# À FAIRE (jour 4) :
# - Comparez avec 01_baseline.py sur les mêmes questions.
# - Posez une question hors sujet : le modèle dit-il "Je ne sais pas" ?
# - Modifiez SYSTEME et k (nombre d'extraits) : qu'est-ce qui change ?
