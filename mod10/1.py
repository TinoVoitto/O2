#Luodaan luokka hissille
class Hissi:
    #Hissillä on alkuun vain ylin ja alin kerros
    def __init__(self, alin, ylin):
        self.ylin = ylin
        self.alin = alin
        #hissi lähtee aina alimmasta kerroksesta
        self.kerros = alin

    #Luodaan moduuli hissin liikkeelle uuteen kerrokseen
    def siirry_kerrokseen(self, uusi_kerros):
        #Jos hissi on halutussa kerroksessa, se ei liiku
        while self.kerros != uusi_kerros:
            #Hissi voi liikkua ylös tai alas
            if uusi_kerros > self.kerros:
                self.kerros_ylös()
            elif uusi_kerros < self.kerros:
                self.kerros_alas()
        print(f"Hissi on päässyt kerrokseen {self.kerros}.")

    #Erillinen moduuli hissille joka liikkuu ylös
    def kerros_ylös(self):
        if self.kerros < self.ylin:
            #Hissi liikkuu yhden kerroksen kerrallaan
            self.kerros += 1
            print(f"Hissi on kerroksessa {self.kerros}.")
        #Hissi ei voi ylittää maksimirajaa
        else:
            print("Hissi on ylimmässä kerroksessa.")

#Sama hissille joka liikkuu alas
    def kerros_alas(self):
        if self.kerros > self.alin:
            self.kerros -= 1
            print(f"Hissi on kerroksessa {self.kerros}.")
        else:
            print("Hissi on alimmaisessa kerroksessa.")

#Testi:
if __name__ == "__main__":
    hissi = Hissi(1, 10)
    hissi.siirry_kerrokseen(3)
    hissi.siirry_kerrokseen(7)
    hissi.siirry_kerrokseen(5)
    hissi.siirry_kerrokseen(1)
