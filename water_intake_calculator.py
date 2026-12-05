klaaside_arv = int(input("Mitu klaasi vett oled täna joonud?"))
joogivesi = klaaside_arv * 250
protsent = joogivesi / 2000 * 100

print(f"Oled oma päevasest veevajadusest täitnud {protsent: .1f}%.")
if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")