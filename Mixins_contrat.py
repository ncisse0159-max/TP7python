import csv
import io
import json
from datetime import datetime


# ----- Mixins de l'enonce -----

class Serializable:
    # Correction : on n'exporte pas l'historique (il contient des datetime)
    # ni les attributs prives (ceux qui commencent par "_")
    def _donnees_publiques(self):
        return {
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if cle != "historique" and not cle.startswith("_")
        }

    def to_json(self):
        return json.dumps(self._donnees_publiques(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        self.historique.append((datetime.now(), self.__dict__.copy()))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


# ----- Extensions -----

# Extension 1 : timestamp des operations
class Horodatable:
    def horodater(self, operation):
        if not hasattr(self, "_horodatages"):
            self._horodatages = []
        self._horodatages.append((operation, datetime.now()))

    def afficher_horodatages(self):
        for operation, date in getattr(self, "_horodatages", []):
            print(f"{date:%Y-%m-%d %H:%M:%S} - {operation}")


# Extension 2 : export CSV
class ExportableCSV:
    def to_csv(self):
        donnees = self._donnees_publiques()
        sortie = io.StringIO()
        writer = csv.DictWriter(sortie, fieldnames=list(donnees.keys()))
        writer.writeheader()
        writer.writerow(donnees)
        return sortie.getvalue()


# ----- Classes metier -----

class Contrat(Serializable, Historisable, Journalisable, Horodatable, ExportableCSV):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description
        self.horodater("creation")

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.horodater("modification")


# Extension 3 : le meme modele applique a une autre classe metier
class Client(Serializable, Historisable, Journalisable, ExportableCSV):
    def __init__(self, id, nom, email):
        Historisable.__init__(self)
        self.id = id
        self.nom = nom
        self.email = email

    def changer_email(self, nouvel_email):
        self.journaliser(f"Changement d'email du client {self.id}")
        self.enregistrer_etat()
        self.email = nouvel_email


if __name__ == "__main__":
    # Exemple de l'enonce
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())

    # Historique et horodatages
    print(len(c.historique), "etat(s) enregistre(s)")
    c.afficher_horodatages()

    # Rechargement depuis le JSON
    c2 = Contrat.from_json(c.to_json())
    print(c2.id, c2.description)

    # Export CSV
    print(c.to_csv())

    # Autre classe metier
    client = Client(7, "Alice", "alice@mail.com")
    client.changer_email("alice@nouveau.com")
    print(client.to_json())
    print(client.to_csv())