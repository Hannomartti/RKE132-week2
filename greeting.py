#Alusta programmi
#küsi kasutajalt perekonnanimi
#küsi kasutajalt sugu (m või n)
#kui sugu == "m", siis
# prindi(Tere, härra (perekonnanimi)!""
#aga kui sugu == "n siis
#prindi(Tere, prouga(perekonnanimi)!"
#Kui sa pole kumbki sugu, siis
#väljasta "tere tulemast, {perekonnanimi}! (sugu pole tähtis)""
#lõpeta programm


perekonnanimi = input ("sisesta oma perekonnanimi:")
sugu = input("Sisesta sugu(m/n):").strip().lower()

if sugu == "m":
    print(f"Tere, härra {perekonnanimi}!")
elif sugu == "n":
    print(f"Tere, proua {perekonnanimi}!")
else:
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei ole tähtis).")

