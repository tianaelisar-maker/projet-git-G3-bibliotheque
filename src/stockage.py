import json
import os

FICHIER_DONNEES = "data/bibliotheque.json"

def charger_donnees():
    if not os.path.exists(FICHIER_DONNEES):
        os.makedirs(os.path.dirname(FICHIER_DONNEES), exist_ok=True)
        donnees_initiales = {
            "livres": [],
            "adherents": [],
            "emprunts": []
        }
        sauvegarder_donnees(donnees_initiales)
        return donnees_initiales

    with open(FICHIER_DONNEES, "r", encoding="utf-8") as f:
        return json.load(f)

def sauvegarder_donnees(donnees):
    os.makedirs(os.path.dirname(FICHIER_DONNEES), exist_ok=True)
    with open(FICHIER_DONNEES, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)
