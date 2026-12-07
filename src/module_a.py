from stockage import charger_donnees, sauvegarder_donnees

def ajouter_livre():
    donnees = charger_donnees()
    isbn = input("ISBN du livre : ").strip()
    if isbn == "":
        print("Erreur : L'ISBN est obligatoir")
        return
    for livre in donnees["livres"]:
        if livre["isbn"] == isbn:
            print("Erreur : Un livre avec cet ISBN existe déjà.")
            return

    titre = input("Titre : ").strip()
    auteur = input("Auteur : ").strip()
    categorie = input("Catégorie : ").strip()
    if titre  == "" or auteur == "" or categorie == "":
        print("Erreur : Le titre, l'auteur et la catégorie sont obligatoires")
        return 
    try:
        exemplaires = int(input("Nombre d'exemplaires disponibles : "))
        if exemplaires < 0:
            print("Le nombre d'exemplaires ne peut pas être négatif.")
            return
    except ValueError:
        print("Erreur : Veuillez entrer un nombre entier valide.")
        return

    nouveau_livre = {
        "isbn": isbn,
        "titre": titre,
        "auteur": auteur,
        "categorie": categorie,
        "exemplaires": exemplaires
    }
    donnees["livres"].append(nouveau_livre)
    sauvegarder_donnees(donnees)
    print(f"Livre '{titre}' ajouté avec succès.")

def lister_livres():
    donnees = charger_donnees()
    livres = donnees["livres"]
    if not livres:
        print("Aucun livre dans le catalogue.")
        return

    print("\n--- LISTE DES LIVRES ---")
    for livre in livres:
        print(f"[{livre['isbn']}] {livre['titre']} - {livre['auteur']} ({livre['categorie']}) | Dispo : {livre['exemplaires']}")

def rechercher_livre():
    donnees = charger_donnees()
    print("\nRechercher par : 1. Titre | 2. Auteur | 3. Catégorie")
    choix = input("Votre choix : ").strip()
    mot_cle = input("Terme de recherche : ").strip().lower()

    criteres = {"1": "titre", "2": "auteur", "3": "categorie"}
    cle = criteres.get(choix)

    if not cle:
        print("Choix invalide.")
        return

    resultats = [l for l in donnees["livres"] if mot_cle in l[cle].lower()]
    
    if not resultats:
        print("Aucun livre trouvé.")
    else:
        print(f"\n--- RÉSULTATS ({len(resultats)}) ---")
        for livre in resultats:
            print(f"[{livre['isbn']}] {livre['titre']} - {livre['auteur']} ({livre['categorie']}) | Dispo : {livre['exemplaires']}")

def modifier_livre():
    donnees = charger_donnees()
    isbn = input("ISBN du livre à modifier : ").strip()

    for livre in donnees["livres"]:
        if livre["isbn"] == isbn:
            print(f"Modification de : {livre['titre']} (laisser vide pour conserver)")
            nouveau_titre = input(f"Nouveau titre [{livre['titre']}] : ").strip()
            nouvel_auteur = input(f"Nouvel auteur [{livre['auteur']}] : ").strip()
            nouvelle_cat = input(f"Nouvelle catégorie [{livre['categorie']}] : ").strip()
            nouveaux_ex = input(f"Nouveaux exemplaires [{livre['exemplaires']}] : ").strip()

            if nouveau_titre:
                livre["titre"] = nouveau_titre
            if nouvel_auteur:
                livre["auteur"] = nouvel_auteur
            if nouvelle_cat:
                livre["categorie"] = nouvelle_cat
            if nouveaux_ex:
                try:
                    val = int(nouveaux_ex)
                    if val >= 0:
                        livre["exemplaires"] = val
                    else:
                        print("Erreur : stock negatif interdit.")
                except ValueError:
                    print("Nombre d'exemplaires ignoré (valeur invalide).")

            sauvegarder_donnees(donnees)
            print("Livre mis à jour avec succès.")
            return

    print("Livre introuvable.")

def supprimer_livre():
    donnees = charger_donnees()
    isbn = input("ISBN du livre à supprimer : ").strip()

    for i, livre in enumerate(donnees["livres"]):
        if livre["isbn"] == isbn:
            confirmation = input(f"Supprimer '{livre['titre']}' ? (o/n) : ").strip().lower()
            if confirmation == "o":
                donnees["livres"].pop(i)
                sauvegarder_donnees(donnees)
                print("Livre supprimé.")
            return

    print("Livre introuvable.")

def afficher_etat_stock():
    donnees = charger_donnees()
    livres = donnees["livres"]
    if not livres:
        print("Le catalogue est vide.")
        return

    total_titres = len(livres)
    total_exemplaires = sum(l["exemplaires"] for l in livres)
    ruptures = [l["titre"] for l in livres if l["exemplaires"] == 0]

    print("\n--- ÉTAT DU STOCK ---")
    print(f"Nombre de titres différents : {total_titres}")
    print(f"Total d'exemplaires en rayon : {total_exemplaires}")
    if ruptures:
        print(f"Livres en rupture de stock (0 dispo) : {', '.join(ruptures)}")
    else:
        print("Aucun livre en rupture de stock.")

def menu_catalogue():
    while True:
        print("\n=== MODULE A : GESTION DU CATALOGUE ===")
        print("1. Ajouter un livre")
        print("2. Lister tous les livres")
        print("3. Rechercher un livre")
        print("4. Modifier un livre")
        print("5. Supprimer un livre")
        print("6. Afficher l'état du stock")
        print("0. Retour au menu principal")
        
        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_livre()
        elif choix == "2":
            lister_livres()
        elif choix == "3":
            rechercher_livre()
        elif choix == "4":
            modifier_livre()
        elif choix == "5":
            supprimer_livre()
        elif choix == "6":
            afficher_etat_stock()
        elif choix == "0":
            break
        else:
            print("Option invalide.")
