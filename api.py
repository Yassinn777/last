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

TRADUCTION_GENRES = {
    "action": "Action",
    "comedie": "Comedy",
    "comédie": "Comedy",
    "horreur": "Horror",
    "drame": "Drama",
    "romance": "Romance",
    "animation": "Animation",
    "thriller": "Thriller",
    "science-fiction": "Sci-Fi",
    "documentaire": "Documentary",
}

def top3_films(genre, pays):
    """Renvoie jusqu'à 3 films selon le genre et le pays demandés."""
    code_pays = CODES_PAYS.get(pays.lower().strip(), pays.upper().strip())
    if len(code_pays) != 2:
        print("Pays non reconnu (saisis un pays comme France, Tunisie, USA ou un code à 2 lettres).")
        return []

    genre_recherche = TRADUCTION_GENRES.get(genre.lower().strip(), genre.strip())

    url = "https://itunes.apple.com/search"
    parametres = {
        "term": genre_recherche,
        "media": "movie",
        "country": code_pays,
        "lang": "fr_fr",
        "limit": 25,
    }

    try:
        reponse = requests.get(url, params=parametres, timeout=10)
    except requests.exceptions.RequestException:
        print("Pas de connexion au réseau.")
        return []

    if reponse.status_code != 200:
        print("Erreur du serveur.")
        return []

    resultats = reponse.json().get("results", [])
    if not resultats:
        print("Aucun film trouvé pour ce genre et ce pays.")
        return []

    films_filtres = [
        film for film in resultats
        if genre_recherche.lower() in film.get("primaryGenreName", "").lower()
        or genre.lower() in film.get("primaryGenreName", "").lower()
    ]
    selection = films_filtres[:3] if films_filtres else resultats[:3]

    top3 = []
    for film in selection:
        top3.append({
            "titre": film.get("trackName", "Inconnu"),
            "realisateur": film.get("artistName", "Inconnu"),
            "annee": film.get("releaseDate", "????")[:4],
            "genre": film.get("primaryGenreName", genre),
            "pays": code_pays,
        })
    return top3