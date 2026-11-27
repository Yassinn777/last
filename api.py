import unicodedata

import requests

CODES_PAYS = {
    "france": "FR",
    "etats-unis": "US",
    "usa": "US",
    "tunisie": "TN",
    "maroc": "MA",
    "algerie": "DZ",
    "espagne": "ES",
    "italie": "IT",
    "japon": "JP",
    "canada": "CA",
    "royaume-uni": "GB",
    "allemagne": "DE",
}

# Identifiants des classements iTunes « top films » par genre.
GENRES = {
    "action": "4401",
    "comedie": "4404",
    "horreur": "4408",
    "drame": "4406",
    "romance": "4412",
    "animation": "4402",
    "anime": "4402",
    "thriller": "4416",
    "science-fiction": "4413",
    "science fiction": "4413",
    "sci-fi": "4413",
    "documentaire": "4405",
}


def _sans_accent(texte):
    decompose = unicodedata.normalize("NFD", texte.strip().lower())
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


def top3_films(genre, pays):
    """Renvoie jusqu'à 3 films du classement iTunes pour le genre et le pays demandés."""
    code_pays = CODES_PAYS.get(_sans_accent(pays), pays.strip())
    if len(code_pays) != 2 or not code_pays.isalpha():
        print("Pays non reconnu (saisis un pays comme France, Tunisie, USA ou un code à 2 lettres).")
        return []
    code_pays = code_pays.upper()

    genre_id = GENRES.get(_sans_accent(genre))
    if not genre_id:
        print(
            "Genre non reconnu (choisis : Action, Comédie, Horreur, Drame, "
            "Romance, Animation, Thriller, Science-fiction, Documentaire)."
        )
        return []

    url = (
        f"https://itunes.apple.com/{code_pays.lower()}"
        f"/rss/topmovies/limit=3/genre={genre_id}/json"
    )
    try:
        reponse = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        print("Pas de connexion au réseau.")
        return []

    if reponse.status_code != 200:
        print("Erreur du serveur.")
        return []

    try:
        entrees = reponse.json().get("feed", {}).get("entry", [])
    except ValueError:
        print("Erreur du serveur.")
        return []

    if isinstance(entrees, dict):
        entrees = [entrees]
    if not entrees:
        print("Aucun film trouvé pour ce genre et ce pays.")
        return []

    top3 = []
    for film in entrees[:3]:
        date_sortie = film.get("im:releaseDate", {}).get("label", "")
        top3.append({
            "titre": film.get("im:name", {}).get("label", "Inconnu"),
            "realisateur": film.get("im:artist", {}).get("label", "Inconnu"),
            "annee": date_sortie[:4] if len(date_sortie) >= 4 else "????",
            "genre": film.get("category", {}).get("attributes", {}).get("label", genre),
            "pays": code_pays,
        })
    return top3