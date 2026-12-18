"""JOUR 1 : poser les questions au LLM SANS documents (pas de RAG).

Objectif : voir où le modèle répond bien, mal, ou invente.
Lancer :  python 01_baseline.py
"""
import json

from common import RACINE, demander_au_llm

questions = json.loads((RACINE / "eval" / "questions.json").read_text(encoding="utf-8"))

for q in questions:
    print("=" * 70)
    print("QUESTION :", q["question"])
    print("ATTENDU  :", q.get("reponse_attendue", "(hors corpus : le bon réflexe est de dire qu'on ne sait pas)"))
    print("-" * 70)
    print("MODÈLE   :", demander_au_llm(q["question"]))

# À FAIRE (jour 1) :
# 1. Ajoutez vos propres questions dans eval/questions.json.
# 2. Modifiez le prompt système dans common.py (ton, longueur, format) et comparez.
# 3. Notez dans cahier_experiences.md les réponses fausses ou inventées.
