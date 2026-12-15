from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, texte):
        donnees = json.loads(texte)
        return cls(**donnees)

    def __lt__(self, autre):
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


livre1 = Livre("1984", "George Orwell", 1949, 9.90)
livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupery", 1943, 12.50)

print(livre1.to_json())

livre_promo = livre1.promo(7.50)
print(livre_promo)

livre_charge = Livre.from_json(livre1.to_json())
print(livre_charge)

livres = [livre1, livre2]
for livre in sorted(livres):
    print(livre)
