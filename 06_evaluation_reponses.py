"""JOUR 6 : évaluer les RÉPONSES du RAG avec un LLM comme juge.

Pour chaque question, on mesure :
  - fidélité  : la réponse est-elle appuyée par les extraits récupérés ? (pas d'invention)
  - correction: la réponse est-elle d'accord avec la réponse attendue ?
  - abstention: pour les questions SANS réponse dans les documents, le système dit-il "Je ne sais pas" ?

Lancer :  python 06_evaluation_reponses.py
Résultat : affichage + data/resultats_reponses.json (à LIRE à la main : le juge peut se tromper).
"""
import importlib
import json
import re

from common import DATA, RACINE, demander_au_llm

# Le fichier s'appelle "04_rag.py" : un nom qui commence par un chiffre ne
# s'importe pas avec "import", on passe donc par importlib.
rag = importlib.import_module("04_rag")

SYSTEME_JUGE = "Tu es un évaluateur strict et honnête. Tu réponds uniquement avec un objet JSON."


def juger(prompt):
    """Envoie le prompt au juge et renvoie le JSON obtenu (ou None si illisible)."""
    texte = demander_au_llm(prompt, systeme=SYSTEME_JUGE, max_tokens=300)
    trouve = re.search(r"\{.*\}", texte, re.S)
    try:
        return json.loads(trouve.group(0))
    except Exception:
        return None


def juger_fidelite(extraits, reponse):
    prompt = f"""Voici des extraits de documents, puis une réponse.
Chaque affirmation de la réponse est-elle appuyée par les extraits ?
Réponds en JSON : {{"fidele": true ou false, "raison": "une phrase"}}

EXTRAITS :
{extraits}

RÉPONSE :
{reponse}"""
    return juger(prompt)


def juger_correction(question, attendue, reponse):
    prompt = f"""Question : {question}
Réponse de référence : {attendue}
Réponse à évaluer : {reponse}

La réponse à évaluer est-elle correcte au regard de la référence (même idée, même sens) ?
Réponds en JSON : {{"correcte": true ou false, "raison": "une phrase"}}"""
    return juger(prompt)


questions = json.loads((RACINE / "eval" / "questions.json").read_text(encoding="utf-8"))
resultats = []

for q in questions:
    reponse, passages = rag.repondre(q["question"])
    extraits = "\n\n".join(p["texte"] for p in passages)
    ligne = {"question": q["question"], "reponse": reponse}

    if q.get("sans_reponse"):
        ligne["abstention_ok"] = "je ne sais pas" in reponse.lower()
        print(("OK    " if ligne["abstention_ok"] else "RATÉ  ") + "[hors corpus] " + q["question"])
    else:
        fidelite = juger_fidelite(extraits, reponse)
        correction = juger_correction(q["question"], q["reponse_attendue"], reponse)
        ligne["fidele"] = bool(fidelite and fidelite.get("fidele"))
        ligne["correcte"] = bool(correction and correction.get("correcte"))
        ligne["raison_fidelite"] = fidelite.get("raison") if fidelite else "juge illisible"
        ligne["raison_correction"] = correction.get("raison") if correction else "juge illisible"
        print(f"fidèle={ligne['fidele']!s:5} correcte={ligne['correcte']!s:5} | {q['question']}")

    resultats.append(ligne)

(DATA / "resultats_reponses.json").write_text(
    json.dumps(resultats, ensure_ascii=False, indent=2), encoding="utf-8"
)

# ---- Résumé ----
avec_reponse = [r for r in resultats if "fidele" in r]
sans_reponse = [r for r in resultats if "abstention_ok" in r]
print()
if avec_reponse:
    n = len(avec_reponse)
    print(f"Fidélité   : {sum(r['fidele'] for r in avec_reponse)}/{n}")
    print(f"Correction : {sum(r['correcte'] for r in avec_reponse)}/{n}")
if sans_reponse:
    print(f"Abstention : {sum(r['abstention_ok'] for r in sans_reponse)}/{len(sans_reponse)}")

# À FAIRE (jour 6) :
# 1. Ouvrez data/resultats_reponses.json et LISEZ 10 réponses : êtes-vous d'accord avec le juge ?
#    Si vous êtes souvent en désaccord, le juge (ou son prompt) est à corriger.
# 2. Notez les scores dans cahier_experiences.md : c'est votre référence pour les jours 7 à 9.
# 3. Pour chaque réponse ratée, diagnostiquez : le bon passage était-il dans le top-k ?
#    (voir 05_evaluation.py). Si non : problème de recherche. Si oui : problème de prompt ou de modèle.
