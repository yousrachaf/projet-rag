# Projet fil rouge : assistant RAG sur la documentation Python

Un projet pour apprendre, étape par étape : prompting, embeddings, RAG, évaluation, puis amélioration, outils et fine-tuning.
Corpus : le tutoriel officiel de Python en français (docs.python.org/fr). Vous apprenez Python en même temps, et vous pouvez **vérifier** les réponses.

## Installation (une seule fois)

1. Installez Python 3.10 ou plus récent (python.org).
2. Ouvrez un terminal dans ce dossier, puis :

```bash
python -m venv .venv
# Mac / Linux :
source .venv/bin/activate
# Windows (PowerShell) :
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

3. Copiez `.env.example` en `.env`, puis choisissez UN fournisseur de LLM en retirant le `#` devant ses lignes :
   Groq ou Ollama (gratuits), Gemini ou OpenRouter (offres gratuites), ou Anthropic (payant).
   Les scripts ne changent pas : seul le fichier `.env` décide du modèle utilisé.
   Les embeddings (recherche) sont toujours gratuits et locaux.

## Ordre des scripts

| Jour | Script | Ce qu'il fait |
|---|---|---|
| 1 | `python 01_baseline.py` | Questions au LLM sans documents |
| 2 | `python 02_ingestion.py` | Télécharge, nettoie, découpe en chunks |
| 3 | `python 03_indexer.py` | Embeddings + test de recherche |
| 4 | `python 04_rag.py` | RAG complet avec sources |
| 5-6 | `python 05_evaluation.py` | Mesure recall@k |

Chaque script finit par une liste « À FAIRE » : ce sont vos exercices du jour.

## Suite du projet (jours 7 à 15)

7. Tester d'autres tailles de chunks. 8. Ajouter la recherche par mots-clés (BM25, bibliothèque `rank_bm25`) et combiner.
9. Ajouter un reranking et la réécriture de question. 10. Donner un outil au modèle (function calling).
11. Tests de sécurité (injection de prompt). 12-14. Fine-tuning LoRA d'une tâche étroite et comparaison.
15. Logs, coûts, README, démonstration.

## Règles de travail

- Un changement à la fois, puis on mesure, puis on note dans `cahier_experiences.md`.
- Commit Git après chaque étape (`git init`, `git add .`, `git commit -m "..."`). Le fichier `.env` est exclu par `.gitignore`.
- Si un script échoue, copiez le message d'erreur complet : c'est presque toujours la meilleure piste.
