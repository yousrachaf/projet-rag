"""JOUR 3 : transformer les chunks en vecteurs, puis tester la recherche.

Lancer :  python 03_indexer.py
(La première fois, le modèle d'embeddings se télécharge : patience.)
"""
from recherche import chercher, construire_index

construire_index()

print("\nTest de recherche :")
question = "Comment créer un environnement virtuel ?"
for resultat in chercher(question, k=3):
    print(f"\nscore {resultat['score']:.2f} | {resultat['titre']}")
    print(resultat["texte"][:300].replace("\n", " "), "...")

# À FAIRE (jour 3) :
# - Essayez 10 questions. Le bon passage est-il dans le top 3 ? Notez les échecs.
# - Essayez une question avec des mots différents de ceux du texte (synonymes).
# - Essayez une question sans rapport avec le corpus : que renvoie la recherche ?
