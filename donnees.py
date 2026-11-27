import json

FICHIER = "donnees.json"

def charger():
    """Charge l'historique des recherches depuis le fichier JSON."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return []

def sauvegarder(elements):
    """Enregistre l'historique des recherches dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(elements, fichier, ensure_ascii=False, indent=2)