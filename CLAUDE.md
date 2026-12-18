# Projet : assistant RAG sur la documentation Python (projet d'apprentissage)

## Contexte
- Je suis débutant en Python et je veux apprendre l'IA appliquée : prompting, embeddings, RAG, évaluation, agents/outils, fine-tuning.
- Le projet est un fil rouge : on ajoute une brique à la fois et on MESURE son effet (voir `05_evaluation.py` et `cahier_experiences.md`).
- Corpus : tutoriel officiel de Python en français (`corpus_urls.txt`).
- Plan : 15 jours à 5 h/jour, scripts numérotés `01_` à `05_`, puis amélioration du RAG, outils, fine-tuning LoRA.

## Comment m'aider (mode apprentissage)
- Réponds en français.
- Avant d'écrire du code, explique en 2 à 4 phrases ce qu'on va faire et pourquoi.
- Écris du code simple et lisible : noms de variables en français, commentaires en français, pas de one-liners compliqués.
- Pour les exercices « À FAIRE » des scripts, ne donne pas la solution tout de suite : donne un indice, laisse-moi essayer, puis relis mon code.
- Quand tu introduis une notion nouvelle (embedding, chunk, recall@k, LoRA...), définis-la en une phrase et relie-la au schéma : RAG hors ligne, réponse en ligne, fine-tuning, autour (agents, évaluation, monitoring).
- Un changement à la fois. Après chaque changement qui touche la recherche ou le prompt : relance `python 05_evaluation.py` et propose une ligne pour `cahier_experiences.md`.
- N'ajoute pas de framework (LangChain, LlamaIndex...) ni de nouvelle dépendance sans me le demander et sans expliquer ce qu'elle apporte.
- Si une demande est ambiguë, pose une question courte plutôt que de deviner.

## Règles de sécurité
- Ne lis, n'affiche et ne commite JAMAIS le fichier `.env` (clé d'API).
- Ne modifie pas `data/` à la main : ces fichiers sont générés par les scripts.
- Ne lance pas de commande destructrice (suppression de dossiers, `git reset --hard`, `git push --force`) sans mon accord explicite.

## Git
- Une branche par étape : `etape-04-rag`, `etape-07-chunking`...
- Messages de commit courts, en français, à l'impératif : « Ajoute la recherche hybride BM25 ».
- Un commit par changement mesuré, avec les scores dans le message si pertinent.

## Commandes utiles
- Installer : `pip install -r requirements.txt` (dans l'environnement `.venv`)
- Ingestion : `python 02_ingestion.py`
- Index : `python 03_indexer.py`
- RAG interactif : `python 04_rag.py`
- Évaluation : `python 05_evaluation.py`
