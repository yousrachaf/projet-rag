"""JOURS 5-6 : mesurer la qualité de la recherche (recall@k).

recall@k = part des questions pour lesquelles la bonne page est dans les k premiers résultats.

Lancer :  python 05_evaluation.py
"""
import json

from common import RACINE
from recherche import chercher

questions = json.loads((RACINE / "eval" / "questions.json").read_text(encoding="utf-8"))
# Les questions "sans_reponse" n'ont pas de page attendue : elles servent au script 06.
questions = [q for q in questions if not q.get("sans_reponse")]
VALEURS_K = (1, 3, 5)

succes = {k: 0 for k in VALEURS_K}
for q in questions:
    sources = [p["source"] for p in chercher(q["question"], k=max(VALEURS_K))]
    for k in VALEURS_K:
        if any(q["source_attendue"] in s for s in sources[:k]):
            succes[k] += 1
    trouve = any(q["source_attendue"] in s for s in sources[:3])
    print(("OK    " if trouve else "RATÉ  ") + q["question"])

print()
for k in VALEURS_K:
    print(f"recall@{k} = {succes[k]}/{len(questions)} = {succes[k] / len(questions):.0%}")

# À FAIRE (jours 5-6) :
# 1. Portez le fichier eval/questions.json à 30-50 questions variées.
# 2. Notez les scores dans cahier_experiences.md : c'est votre RÉFÉRENCE.
# 3. Jour 6 : écrivez un second script qui génère les réponses RAG et demande
#    à un LLM de juger, pour chacune, si elle est fidèle aux extraits (oui/non).
