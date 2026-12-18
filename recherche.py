"""Embeddings + recherche par similarité (version minimale, sans base vectorielle).

Dans le guide, c'est le trio "Embeddings -> Base vecteurs -> Recherche".
Ici, la "base vectorielle" est simplement un fichier numpy. Plus tard (jour 3+),
vous pourrez la remplacer par Chroma ou pgvector.
"""
import json

import numpy as np
from sentence_transformers import SentenceTransformer

from common import DATA, MODELE_EMBEDDING

_modele = None
_chunks = None
_vecteurs = None


def _charger_modele():
    global _modele
    if _modele is None:
        _modele = SentenceTransformer(MODELE_EMBEDDING)
    return _modele


def construire_index():
    """Calcule le vecteur de chaque chunk et le sauvegarde."""
    chunks = json.loads((DATA / "chunks.json").read_text(encoding="utf-8"))
    textes = [c["texte"] for c in chunks]
    vecteurs = _charger_modele().encode(textes, normalize_embeddings=True, show_progress_bar=True)
    np.save(DATA / "vecteurs.npy", vecteurs)
    print(f"{len(chunks)} chunks indexés ({vecteurs.shape[1]} dimensions par vecteur).")


def chercher(question, k=5):
    """Renvoie les k chunks les plus proches du sens de la question."""
    global _chunks, _vecteurs
    if _chunks is None:
        _chunks = json.loads((DATA / "chunks.json").read_text(encoding="utf-8"))
        _vecteurs = np.load(DATA / "vecteurs.npy")

    vecteur_question = _charger_modele().encode([question], normalize_embeddings=True)[0]
    scores = _vecteurs @ vecteur_question          # similarité cosinus (vecteurs normalisés)
    meilleurs = np.argsort(-scores)[:k]            # indices des k plus grands scores
    return [dict(_chunks[i], score=float(scores[i])) for i in meilleurs]
