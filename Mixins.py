from abc import ABC, abstractmethod
from datetime import datetime
import json


# ----- Mixins de l'enonce -----

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")


# ----- Extensions -----

# Mixin abstrait : les classes qui l'utilisent doivent definir donnees()
class Serializable(ABC):
    @abstractmethod
    def donnees(self):
        """Retourne un dictionnaire avec les champs a serialiser."""

    def to_json(self):
        return json.dumps(self.donnees(), ensure_ascii=False)


# Mixin qui garde l'historique des actions
class Historisable:
    def enregistrer_action(self, action):
        if not hasattr(self, "_historique"):
            self._historique = []
        self._historique.append((datetime.now(), action))

    def afficher_historique(self):
        for date, action in getattr(self, "_historique", []):
            print(f"{date:%Y-%m-%d %H:%M:%S} - {action}")


# ----- Classe principale -----

class Document(Horodatable, Validable, Historisable, Serializable):
    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def donnees(self):
        return {"titre": self.titre, "contenu": self.contenu}

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_action("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()

    print(doc.to_json())
    doc.afficher_historique()

    # Cas d'erreur : titre vide
    try:
        Document("", "Sans titre").sauvegarder()
    except ValueError as e:
        print("Erreur:", e)

    # Un mixin abstrait ne s'instancie pas sans donnees()
    try:
        Serializable()
    except TypeError as e:
        print("Erreur:", e)