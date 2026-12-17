from module_a import menu_catalogue
from module_b import menu_adherents

def menu_principal():
    while True:
        print("\n==========================================")
        print("   GESTION DE BIBLIOTHÈQUE UNIVERSITAIRE  ")
        print("==========================================")
        print("1. Gestion du Catalogue (Module A)")
        print("2. Gestion des Adhérents (Module B)")
        print("3. Gestion des Emprunts et Retours (Module C)")
        print("0. Quitter")
        
        choix = input("Votre choix : ").strip()
        if choix == "1":
            menu_catalogue()
        elif choix == "2":
           menu_adherents()
        elif choix == "3":
            print("Module C en cours d'intégration...")
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu_principal()
