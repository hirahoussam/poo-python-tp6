from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        if not isinstance(self.titre, str) or not isinstance(self.realisateur, str):
            raise TypeError("Le titre et le realisateur doivent etre des chaines")

        if not self.titre or not self.realisateur:
            raise ValueError("Le titre et le realisateur ne doivent pas etre vides")

        if not isinstance(self.annee, int) or isinstance(self.annee, bool):
            raise TypeError("L'annee doit etre un entier")

        if not isinstance(self.note, (int, float)) or isinstance(self.note, bool):
            raise TypeError("La note doit etre un nombre")

        if self.note < 0 or self.note > 10:
            raise ValueError("La note doit etre entre 0 et 10")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    @classmethod
    def from_json(cls, texte):
        donnees = json.loads(texte)
        return cls(**donnees)

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


def favoris_to_json(favoris):
    donnees = [asdict(film) for film in favoris]
    return json.dumps(donnees, ensure_ascii=False)


def favoris_from_json(texte):
    donnees = json.loads(texte)
    return [Film(**film) for film in donnees]
