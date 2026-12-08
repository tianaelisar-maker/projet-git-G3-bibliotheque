import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from stockage import charger_donnees


def test_chargement_livres():
  donnees = charger_donnees()
  assert "livres" in donnees
  assert len(donnees["livres"]) >= 3
  print("Test du catalogue reussi :", len(donnees["livres"]), "livres charges.")


if __name__ == "__main__":
  test_chargement_livres()
