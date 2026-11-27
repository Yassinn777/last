import api
import donnees

while True:
    print("\n=== TOP 3 FILMS PAR GENRE ET PAYS ===")
    print("1. Chercher le Top 3")
    print("2. Voir l'historique")
    print("3. Quitter")
    choix = input("Votre choix : ").strip()

    if choix == "1":
        genre = input("Genre du film (ex : Action, Comédie, Horreur, Drame) : ").strip()
        pays = input("Pays (ex : France, Tunisie, USA, Japon) : ").strip()

        if not genre or not pays:
            print("Veuillez saisir un genre et un pays.")
            continue

        films = api.top3_films(genre, pays)
        if films:
            print(f"\nTop {len(films)} ({genre} - {pays.upper()}) :")
            for numero, film in enumerate(films, 1):
                print(f"  {numero}. {film['titre']} ({film['annee']}) - Réalisateur : {film['realisateur']} [{film['genre']}]")

            historique = donnees.charger()
            historique.append({
                "genre": genre,
                "pays": pays,
                "top3": films,
            })
            donnees.sauvegarder(historique)
            print("Recherche enregistrée dans donnees.json.")

    elif choix == "2":
        historique = donnees.charger()
        if not historique:
            print("Aucune recherche enregistrée.")
        else:
            for index, element in enumerate(historique, 1):
                print(f"\nRecherche n°{index} : {element['genre']} ({element['pays']})")
                for numero, film in enumerate(element["top3"], 1):
                    print(f"  {numero}. {film['titre']} ({film['annee']}) - Réalisateur : {film['realisateur']} [{film['genre']}]")

    elif choix == "3":
        print("Au revoir !")
        break
    else:
        print("Choix invalide, veuillez réessayer.")
