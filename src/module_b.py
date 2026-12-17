"""Module B : gestion des adhérents."""
from stockage import charger_donnees, sauvegarder_donnees

def trouver_adherent(donnees, matricule):
    for adherent in donnees["adherents"]:
        if adherent["matricule"] == matricule:
            return adherent
    return None

def emprunts_en_cours(donnees, matricule):
    return [e for e in donnees["emprunts"]
        if e["matricule"] == matricule and not e.get("date_retour")]

def inscrire_adherent():
    donnees = charger_donnees()
    matricule = input("Matricule : ").strip()
    if not matricule:
        print("Erreur : le matricule est obligatoire.")
        return
    if trouver_adherent(donnees, matricule):
        print("Erreur : ce matricule existe déjà.")
        return
    nom = input("Nom : ").strip()
    filiere = input("Filière : ").strip()
    if not nom or not filiere:
        print("Erreur : le nom et la filière sont obligatoires.")
        return
    donnees["adherents"].append(
        {"matricule": matricule, "nom": nom, "filiere": filiere})
    sauvegarder_donnees(donnees)
    print(f"Adhérent '{nom}' inscrit avec succès.")


def modifier_adherent():
    donnees = charger_donnees()
    adherent = trouver_adherent(donnees, input("Matricule : ").strip())
    if not adherent:
        print("Adhérent introuvable.")
        return
    nom = input(f"Nouveau nom [{adherent['nom']}] : ").strip()
    filiere = input(f"Nouvelle filière [{adherent['filiere']}] : ").strip()
    adherent["nom"] = nom or adherent["nom"]
    adherent["filiere"] = filiere or adherent["filiere"]
    sauvegarder_donnees(donnees)
    print("Adhérent mis à jour.")

def supprimer_adherent():
    donnees = charger_donnees()
    matricule = input("Matricule : ").strip()
    adherent = trouver_adherent(donnees, matricule)
    if not adherent:
        print("Adhérent introuvable.")
    elif emprunts_en_cours(donnees, matricule):
        print("Suppression refusée : des livres ne sont pas rendus.")
    elif input(f"Supprimer '{adherent['nom']}' ? (o/n) : ").strip().lower() == "o":
        donnees["adherents"].remove(adherent)
        sauvegarder_donnees(donnees)
        print("Adhérent supprimé.")


def menu_adherents():
    actions = {"1": inscrire_adherent, "2": modifier_adherent, "3": supprimer_adherent}
    while True:
        print("\n=== MODULE B : GESTION DES ADHÉRENTS ===")
        print("1. Inscrire un adhérent")
        print("2. Modifier un adhérent")
        print("3. Supprimer un adhérent")
        print("0. Retour au menu principal")
        choix = input("Choix : ").strip()
        if choix == "0":
            break
        if choix in actions:
            actions[choix]()
        else:
            print("Option invalide.")
            