"""JOURS 2 : télécharger les pages, nettoyer le texte, découper en chunks.

Lancer :  python 02_ingestion.py
Résultat : data/chunks.json
"""
import json
import re

import requests
from bs4 import BeautifulSoup

from common import DATA, RACINE


def telecharger_page(url):
    """Télécharge une page web et renvoie (titre, texte propre)."""
    reponse = requests.get(url, timeout=30)
    reponse.raise_for_status()
    soupe = BeautifulSoup(reponse.text, "html.parser")

    corps = soupe.find("div", role="main") or soupe.body
    for balise in corps.find_all(["script", "style", "nav"]):
        balise.decompose()

    titre = soupe.title.get_text(strip=True) if soupe.title else url
    texte = corps.get_text("\n")
    texte = re.sub(r"[ \t]+", " ", texte)
    texte = re.sub(r"\n{3,}", "\n\n", texte)
    return titre, texte.strip()


def decouper(texte, taille=800, chevauchement=150):
    """Découpe un texte en morceaux d'environ `taille` caractères.

    On coupe entre les paragraphes, et on répète la fin du morceau précédent
    (`chevauchement`) au début du suivant pour ne pas perdre le contexte.
    """
    paragraphes = [p.strip() for p in texte.split("\n\n") if p.strip()]
    chunks, courant = [], ""
    for p in paragraphes:
        if courant and len(courant) + len(p) > taille:
            chunks.append(courant)
            courant = courant[-chevauchement:] + "\n\n" + p
        else:
            courant = (courant + "\n\n" + p) if courant else p
    if courant:
        chunks.append(courant)
    return chunks


def main():
    urls = [u.strip() for u in (RACINE / "corpus_urls.txt").read_text().splitlines() if u.strip()]
    tous_les_chunks = []

    for url in urls:
        try:
            titre, texte = telecharger_page(url)
        except Exception as erreur:
            print(f"ÉCHEC {url} : {erreur}")
            continue
        morceaux = decouper(texte)
        print(f"{len(morceaux):3d} chunks  <- {titre}")
        for morceau in morceaux:
            tous_les_chunks.append(
                {"id": len(tous_les_chunks), "source": url, "titre": titre, "texte": morceau}
            )

    (DATA / "chunks.json").write_text(
        json.dumps(tous_les_chunks, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\nTotal : {len(tous_les_chunks)} chunks enregistrés dans data/chunks.json")


if __name__ == "__main__":
    main()

# À FAIRE (jour 2) :
# - Ouvrez data/chunks.json et lisez 10 chunks : sont-ils compréhensibles seuls ?
# - Changez `taille` et `chevauchement`, relancez, comparez le nombre de chunks.
# - Ajoutez d'autres URLs dans corpus_urls.txt.
