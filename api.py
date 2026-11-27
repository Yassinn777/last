import random
import requests


def estimer_budget(pays_data):
    """Estime le niveau de budget selon la région et sous-région renvoyées par l'API."""
    region = pays_data.get("region", "")
    subregion = pays_data.get("subregion", "")

    if region == "Africa" or subregion in ("South-Eastern Asia", "Southern Asia", "Central America", "South America"):
        return "petit"
    elif subregion in ("Eastern Europe", "Southern Europe", "Western Asia", "Caribbean"):
        return "moyen"
    else:
        return "grand"


def obtenir_temperature(lat, lon):
    """Récupère la température actuelle via l'API Open-Meteo."""
    url = "https://api.open-meteo.com/v1/forecast"
    parametres = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
    }
    try:
        reponse = requests.get(url, params=parametres, timeout=8)
        if reponse.status_code == 200:
            return reponse.json().get("current_weather", {}).get("temperature")
    except requests.exceptions.RequestException:
        return None
    return None


def correspond_climat(temp, climat):
    if temp is None:
        return False
    if climat == "chaud":
        return temp >= 22
    elif climat == "doux":
        return 13 <= temp < 22
    elif climat == "froid":
        return temp < 13
    return False


def recommander_destinations(climat, budget):
    """Récupère les pays depuis REST Countries API et filtre par budget et météo en direct."""
    climat = climat.strip().lower()
    budget = budget.strip().lower()

    if climat not in ("chaud", "doux", "froid"):
        print("Climat non reconnu (choisis : chaud, doux ou froid).")
        return []

    if budget not in ("petit", "moyen", "grand"):
        print("Budget non reconnu (choisis : petit, moyen ou grand).")
        return []

    url_pays = "https://restcountries.com/v3.1/all?fields=name,capital,capitalInfo,region,subregion,translations"
    try:
        reponse = requests.get(url_pays, timeout=15)
        if reponse.status_code != 200:
            print("Erreur lors de la récupération des pays.")
            return []
        tous_les_pays = reponse.json()
    except requests.exceptions.RequestException:
        print("Pas de connexion au réseau.")
        return []

    candidats = []
    for p in tous_les_pays:
        capitales = p.get("capital", [])
        coords = p.get("capitalInfo", {}).get("latlng", [])
        if capitales and len(coords) == 2 and estimer_budget(p) == budget:
            candidats.append(p)

    random.shuffle(candidats)

    recommandations = []
    for p in candidats[:15]:
        nom_fr = p.get("translations", {}).get("fra", {}).get("common") or p.get("name", {}).get("common", "Inconnu")
        capitale = p["capital"][0]
        lat, lon = p["capitalInfo"]["latlng"]

        temp = obtenir_temperature(lat, lon)
        if correspond_climat(temp, climat):
            recommandations.append({
                "ville": capitale,
                "pays": nom_fr,
                "region": p.get("region", ""),
                "budget": budget,
                "temperature": temp,
            })
            if len(recommandations) == 3:
                break

    return recommandations