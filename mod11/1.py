class Julkaisu:
    def __init__(self, name):
        self.name = name

class Lehti(Julkaisu):
    def __init__(self, name, päätoimittaja):
        super().__init__(name)
        self.päätoimittaja = päätoimittaja

    def tulosta_tiedot(self):
        print(self.name, self.päätoimittaja)

class Kirja(Julkaisu):
    def __init__(self, name, author, pages):
        super().__init__(name)
        self.author = author
        self.pages = pages

    def tulosta_tiedot(self):
        print(self.name, self.author, self.pages)

lehti = Lehti("Aku Ankka", "Aki Hyyppä")
kirja = Kirja("Hytti n:o 6", "Rosa Liksom", 200)

print(lehti.name)
print(kirja.name)
kirja.tulosta_tiedot()
lehti.tulosta_tiedot()