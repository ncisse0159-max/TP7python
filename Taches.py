import copy
from datetime import datetime


class ValidationMixin:
    def valider_titre(self):
        # TODO : lever une ValueError si le titre est absent ou vide
        ...


class HistoriqueMixin:
    def _sauvegarder_version(self):
        # TODO : ajouter l'ancienne description (et sa date) a une liste
        ...

    def afficher_historique(self):
        # TODO : afficher les anciennes versions
        ...


class JournalisationMixin:
    def journaliser(self, action):
        # TODO : print avec datetime.now()
        ...


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        # TODO : stocker titre, description, date de creation
        # TODO : valider le titre, journaliser la creation
        ...

    def mettre_a_jour(self, description):
        # TODO : sauvegarder l'ancienne version, changer la description,
        #        journaliser la modification
        ...