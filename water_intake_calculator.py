# Sea eesmärgiks 2000 ml (ehk 2 liitrit).
# Küsi kasutajalt: "Mitu klaasi vett oled täna joonud?".
# Teisenda klaasid milliliitriteks (1 klaas = 250 ml).
# Arvuta mitu protsenti on joodud kogu eesmärgist: (joodud_kogus / eesmärk) * 100.
# Kui protsent on alla 50, siis väljasta: "Joo rohkem vett, keha vajab seda!".
# Muidu, kui protsent on alla 100, siis väljasta: "Tubli, jätka samas vaimus!".
# Muidu (kui protsent on 100 või rohkem), siis väljasta: "Suurepärane, oled oma päevase eesmärgi täitnud!".


# Seadistame algandmed
eesmark_ml = 2000
klaas_ml = 250

klaasid = int(input("Mitu klaasi vett oled täna joonud? "))

joodud_kogus = klaasid * klaas_ml
protsent = (joodud_kogus / eesmark_ml) * 100

print(f"Oled täitnud {protsent}% oma päevanormist.")

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")