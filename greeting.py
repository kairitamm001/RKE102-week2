#Küsi kasutajalt: "Mis on sinu perekonnanimi ja sugu? (m/n)". 
#Salvesta vastus muutujasse last name ja gender.
#Kui gender on võrdne tähega "m", siis väljasta ekraanile: "Tere härra, [Perekonnanimi]!"
#Muidu, kui gender on võrdne tähega "n", siis väljasta ekraanile: "Tere proua, [Perekonnanimi]".
#Muidu (kui sisestus oli midagi muud), siis väljasta ekraanile: "Tere tulemast! (sugu ei olegi tähtis)."
#Lõpeta programm.

# Küsime kasutajalt andmed

lastname = input("Sisesta oma perekonnanimi: ")
gender = input("Vali sugu (m/n): ")

# Kontrollime sugu ja tervitame vastavalt
if gender == "m":
    print(f"Tere, härra {lastname}!")
elif gender == "n":
    print(f"Tere, proua {lastname}!")
else:
    print(f"Tere tulemast, {lastname}! (sugu ei olegi tähtis).")