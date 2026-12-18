"""Fonctions et réglages partagés par tous les scripts du projet.

Le fournisseur de LLM se choisit dans le fichier .env (voir .env.example) :
  ollama (gratuit, sur votre ordinateur), groq / gemini / openrouter (offres gratuites),
  anthropic (payant). Les scripts n'ont pas besoin de changer.
"""
import os
import time
from pathlib import Path

from dotenv import load_dotenv

# Charge les réglages et la clé d'API depuis le fichier .env
load_dotenv()

RACINE = Path(__file__).parent
DATA = RACINE / "data"          # fichiers générés (chunks, vecteurs...)
DATA.mkdir(exist_ok=True)

# Modèle d'embeddings (gratuit, tourne sur votre ordinateur, comprend le français)
MODELE_EMBEDDING = "paraphrase-multilingual-MiniLM-L12-v2"

# ---------------------------------------------------------------------------
# Choix du fournisseur de LLM
# ---------------------------------------------------------------------------
FOURNISSEUR = os.getenv("LLM_FOURNISSEUR", "anthropic").lower()

# Fournisseurs "compatibles OpenAI" : (adresse, nom de la variable de clé, modèle par défaut)
FOURNISSEURS_OPENAI = {
    "ollama": ("http://localhost:11434/v1", None, "llama3.2"),
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "llama-3.3-70b-versatile"),
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai/", "GEMINI_API_KEY", None),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", None),
}

_MODELE_DEFAUT = {"anthropic": "claude-sonnet-5-5"}
if FOURNISSEUR in FOURNISSEURS_OPENAI:
    _MODELE_DEFAUT[FOURNISSEUR] = FOURNISSEURS_OPENAI[FOURNISSEUR][2]

# Vous pouvez imposer un modèle avec LLM_MODELE dans le fichier .env
MODELE_LLM = os.getenv("LLM_MODELE") or _MODELE_DEFAUT.get(FOURNISSEUR)

NB_ESSAIS = 4  # en cas de limite de débit (erreur 429), on attend puis on réessaie


def _appeler_une_fois(prompt, systeme, max_tokens):
    if FOURNISSEUR == "anthropic":
        if not os.getenv("ANTHROPIC_API_KEY"):
            raise RuntimeError(
                "Aucun fournisseur configuré. Ouvrez le fichier .env et choisissez-en un "
                "(voir .env.example), par exemple Groq ou Ollama qui sont gratuits."
            )
        import anthropic

        client = anthropic.Anthropic()
        reponse = client.messages.create(
            model=MODELE_LLM,
            max_tokens=max_tokens,
            system=systeme,
            messages=[{"role": "user", "content": prompt}],
        )
        return reponse.content[0].text

    if FOURNISSEUR in FOURNISSEURS_OPENAI:
        from openai import OpenAI

        adresse, variable_cle, _ = FOURNISSEURS_OPENAI[FOURNISSEUR]
        cle = os.getenv(variable_cle) if variable_cle else "ollama"  # Ollama n'a pas de clé
        if not cle:
            raise RuntimeError(f"Clé manquante : ajoutez {variable_cle}=... dans le fichier .env")
        if not MODELE_LLM:
            raise RuntimeError(
                f"Précisez le modèle pour {FOURNISSEUR} : ajoutez LLM_MODELE=nom-du-modele "
                "dans le fichier .env (la liste est dans la console du fournisseur)."
            )
        client = OpenAI(base_url=adresse, api_key=cle)
        reponse = client.chat.completions.create(
            model=MODELE_LLM,
            max_tokens=max_tokens,
            messages=[
                {"role": "system", "content": systeme},
                {"role": "user", "content": prompt},
            ],
        )
        return reponse.choices[0].message.content or ""

    raise RuntimeError(
        f"Fournisseur inconnu : {FOURNISSEUR}. Choix : anthropic, ollama, groq, gemini, openrouter."
    )


def demander_au_llm(prompt, systeme="Tu es un assistant utile. Réponds en français.", max_tokens=2000):
    """Envoie un prompt au LLM choisi dans .env et renvoie le texte de la réponse."""
    for essai in range(1, NB_ESSAIS + 1):
        try:
            return _appeler_une_fois(prompt, systeme, max_tokens)
        except Exception as erreur:
            limite_atteinte = getattr(erreur, "status_code", None) == 429
            if limite_atteinte and essai < NB_ESSAIS:
                attente = 20 * essai
                print(f"[limite de débit atteinte, nouvelle tentative dans {attente} s]")
                time.sleep(attente)
                continue
            raise
