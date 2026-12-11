class Begikas:
    vardas = ""
    komanda = ""
    laikas = 1
    distancija = 0
    amziaus_grupe = ""

    def apskaiciuok_greiti(self):
        return self.distancija / self.laikas

begikai = []
with open("duomenys.csv", encoding="UTF-8") as failas:
    for eilute in failas:
        duomenys = eilute.replace("\n", "").split(",")
        begikas = Begikas()
        begikas.vardas = duomenys[0]
        # ...
        # ...
        begikai.append(begikas)
   
with open("rezultatai.csv", "w", encoding="UTF-8") as failas:
    for b in begikai:
        failas.write(b.vardas + "," + str(b.apskaiciuok_greiti()) + "," + "..." + "\n")
