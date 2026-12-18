"""DIAGNOSTIC : quel fournisseur, quelle adresse, quels modèles sont accessibles avec votre clé ?

Lancer :  python diagnostic_llm.py
Le script n'affiche jamais votre clé en entier.
"""
import os

import common
from openai import OpenAI

print("Fournisseur configuré :", common.FOURNISSEUR)
print("Modèle demandé        :", common.MODELE_LLM)

if common.FOURNISSEUR not in common.FOURNISSEURS_OPENAI:
    print("Ce diagnostic concerne ollama, groq, gemini et openrouter.")
    raise SystemExit

adresse, variable_cle, _ = common.FOURNISSEURS_OPENAI[common.FOURNISSEUR]
cle = os.getenv(variable_cle) if variable_cle else "ollama"
print("Adresse utilisée      :", adresse)

if variable_cle:
    if not cle:
        print(f"PROBLÈME : la variable {variable_cle} est vide ou absente du fichier .env")
        raise SystemExit
    print(f"Clé                   : {len(cle)} caractères, commence par {cle[:4]!r}")
    if cle != cle.strip() or '"' in cle or "'" in cle:
        print("ATTENTION : la clé contient un espace ou des guillemets. Retirez-les dans .env.")

client = OpenAI(base_url=adresse, api_key=cle)

print("\n--- 1. Liste des modèles accessibles avec cette clé ---")
try:
    modeles = [m.id for m in client.models.list().data]
except Exception as erreur:
    print("ÉCHEC :", type(erreur).__name__, "-", erreur)
    raise SystemExit

if not modeles:
    print("La liste est VIDE : cette clé n'a accès à aucun modèle.")
    raise SystemExit
for nom in modeles:
    print("  ", nom)

print("\n--- 2. Test d'un tout petit appel (quelques tokens) ---")
IGNORES = ("whisper", "orpheus", "guard", "safeguard", "tts", "embed")
essais = [m for m in modeles if not any(mot in m.lower() for mot in IGNORES)][:6]
for nom in essais:
    try:
        client.chat.completions.create(
            model=nom, max_tokens=5, messages=[{"role": "user", "content": "Dis bonjour."}]
        )
        print(f"  OK     {nom}")
        print(f"\nCOPIEZ CETTE LIGNE DANS .env :  LLM_MODELE={nom}")
        break
    except Exception as erreur:
        print(f"  ÉCHEC  {nom} : {type(erreur).__name__}")
else:
    print("Aucun modèle n'a répondu : le compte semble limité. Voyez les explications du guide.")