from dataclasses import dataclass
from Pubblicazioni.model.author import Author

@dataclass
class Collaboration:
    a1 : Author # Object Relational Mapping (ORM), anziché memorizzare
    a2 : Author # l'id dell'autore, memorizzo direttamente l'oggetto Author
    p : int

    def __str__(self):
        return f'{self.a1} - {self.a2}: {self.p}'