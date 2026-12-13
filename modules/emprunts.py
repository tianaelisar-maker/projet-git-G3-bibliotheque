
from stockage import charger_donnees, sauvegarder_donnees
from datetime import date, timedelta

DUREE_EMPRUNT = 14
PENALITE_PAR_JOUR = 1000
MAX_EMPRUNTS = 3

def enregistrer_emprunt():
    donnees = charger_donnees()

    isbn = input("ISBN du livre : ").strip()
    matricule = input("Matricule de l'etudiant : ").strip()

    livre_trouve = None

    for livre in donnees["livres"]:
        if livre["isbn"] == isbn:
            livre_trouve = livre
            break

    if livre_trouve is None:
        print("Erreur : Livre introuvable.")
        return

    adherent_trouve = None

    for adherent in donnees["adherents"]:
        if adherent["matricule"] == matricule:
            adherent_trouve = adherent
            break

    if adherent_trouve is None:
        print("Erreur : Adherent introuvable.")
        return

    if livre_trouve["exemplaires"] <= 0:
        print("Erreur : Aucun exemplaire disponible.")
        return

    emprunts_actifs = 0

    for emprunt in donnees["emprunts"]:
        if emprunt["matricule"] == matricule and emprunt["date_retour_effective"] is None:
            emprunts_actifs += 1

    if emprunts_actifs >= MAX_EMPRUNTS:
        print("Erreur : L'etudiant a atteint la limite de 3 emprunts.")
        return

    date_emprunt = date.today()
    date_retour_prevue = date_emprunt + timedelta(days=DUREE_EMPRUNT)

    nouvel_emprunt = {
        "id": len(donnees["emprunts"]) + 1,
        "isbn": isbn,
        "matricule": matricule,
        "date_emprunt": date_emprunt.isoformat(),
        "date_retour_prevue": date_retour_prevue.isoformat(),
        "date_retour_effective": None
    }

    donnees["emprunts"].append(nouvel_emprunt)
    livre_trouve["exemplaires"] -= 1

    sauvegarder_donnees(donnees)

    print("Emprunt enregistre avec succes !")
    print(f"Date de retour prevue : {date_retour_prevue}")

def enregistrer_retour():
    donnees = charger_donnees()

    identifiant = input("ID de l'emprunt : ").strip()

    emprunt_trouve = None

    for emprunt in donnees["emprunts"]:
        if str(emprunt["id"]) == identifiant:
            emprunt_trouve = emprunt
            break

    if emprunt_trouve is None:
        print("Erreur : Emprunt introuvable.")
        return

    if emprunt_trouve["date_retour_effective"] is not None:
        print("Erreur : Ce livre a deja ete retourne.")
        return

    date_retour = date.today()
    emprunt_trouve["date_retour_effective"] = date_retour.isoformat()

    for livre in donnees["livres"]:
        if livre["isbn"] == emprunt_trouve["isbn"]:
            livre["exemplaires"] += 1
            break

    date_prevue = date.fromisoformat(emprunt_trouve["date_retour_prevue"])
    retard = (date_retour - date_prevue).days

    if retard > 0:
        penalite = retard * PENALITE_PAR_JOUR
        print(f"Retour en retard de {retard} jour(s).")
        print(f"Penalite : {penalite} Ar")
    else:
        print("Retour effectue dans les delais.")

    sauvegarder_donnees(donnees)
    print("Retour enregistre avec succes !")

def lister_emprunts():
    donnees = charger_donnees()

    if not donnees["emprunts"]:
        print("Aucun emprunt enregistre.")
        return

    for emprunt in donnees["emprunts"]:
        statut = "En cours" if emprunt["date_retour_effective"] is None else "Retourne"

        print("--------------------------------")
        print(f"ID : {emprunt['id']}")
        print(f"ISBN : {emprunt['isbn']}")
        print(f"Matricule : {emprunt['matricule']}")
        print(f"Date d'emprunt : {emprunt['date_emprunt']}")
        print(f"Retour prevu : {emprunt['date_retour_prevue']}")
        print(f"Statut : {statut}")

def menu_emprunts():
    while True:
        print("\n===== GESTION DES EMPRUNTS =====")
        print("1. Enregistrer un emprunt")
        print("2. Enregistrer un retour")
        print("3. Lister les emprunts")
        print("4. Détecter les emprunts en retard")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            enregistrer_emprunt()
        elif choix == "2":
            enregistrer_retour()
        elif choix == "3":
            lister_emprunts()
        elif choix == "4":
            detecter_retards()
        elif choix == "0":
            break
        else:
            print("Choix invalide.")
def detecter_retards():
    donnees = charger_donnees()
    aujourd_hui = date.today()

    retard_trouve = False

    for emprunt in donnees["emprunts"]:

        if emprunt["date_retour_effective"] is None:

            date_prevue = date.fromisoformat(
                emprunt["date_retour_prevue"]
            )

            retard = (aujourd_hui - date_prevue).days

            if retard > 0:
                retard_trouve = True
                penalite = retard * PENALITE_PAR_JOUR

                print("----------------------------")
                print(f"ID emprunt : {emprunt['id']}")
                print(f"ISBN : {emprunt['isbn']}")
                print(f"Retard : {retard} jour(s)")
                print(f"Pénalité : {penalite} Ar")

    if not retard_trouve:
        print("Aucun emprunt en retard.")
    