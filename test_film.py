import unittest
import json
from dataclasses import FrozenInstanceError
from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):

    def setUp(self):
        self.film = Film("Titanic", "James Cameron", 1997, 9.0)

    def test_creation(self):
        self.assertEqual(self.film.titre, "Titanic")
        self.assertEqual(self.film.note, 9.0)

    def test_to_json(self):
        resultat = json.loads(self.film.to_json())
        self.assertEqual(resultat["titre"], "Titanic")

    def test_est_classique(self):
        self.assertTrue(self.film.est_classique())

    def test_film_recent(self):
        film = Film("Avatar", "James Cameron", 2009, 8.5)
        self.assertFalse(film.est_classique())

    def test_immutabilite(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 10.0

    def test_slots(self):
        with self.assertRaises((AttributeError, TypeError)):
            self.film.prix = 20

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Realisateur", 2020, 12)

    def test_note_negative(self):
        with self.assertRaises(ValueError):
            Film("Film", "Realisateur", 2020, -1)

    def test_type_note(self):
        with self.assertRaises(TypeError):
            Film("Film", "Realisateur", 2020, "8")

    def test_annee_invalide(self):
        with self.assertRaises(TypeError):
            Film("Film", "Realisateur", "2020", 8.0)

    def test_valeur_nulle(self):
        with self.assertRaises(TypeError):
            Film(None, "Realisateur", 2020, 8.0)

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Film("", "Realisateur", 2020, 8.0)

    def test_from_json(self):
        texte = self.film.to_json()
        film = Film.from_json(texte)
        self.assertEqual(film, self.film)

    def test_tri_par_note(self):
        film1 = Film("Film 1", "Realisateur 1", 2000, 7.0)
        film2 = Film("Film 2", "Realisateur 2", 2001, 9.0)
        films = sorted([film2, film1])
        self.assertEqual(films[0].note, 7.0)

    def test_favoris_json(self):
        film1 = Film("Film 1", "Realisateur 1", 2000, 7.0)
        film2 = Film("Film 2", "Realisateur 2", 2001, 9.0)
        favoris = [film1, film2]
        texte = favoris_to_json(favoris)
        resultat = favoris_from_json(texte)
        self.assertEqual(resultat, favoris)


if __name__ == "__main__":
    unittest.main()
