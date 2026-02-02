""" """ """ Kirjutame koos programmi, mis küsib kasutajalt, mis päev on homme (tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna:
"tööpäev"
"Või puhkepäev" """

#Alusta programmi.
#Küsi kasutajalt: "mis päev on homme?" (tööpäev/puhkepäev)"".
#Salvesta vastus muutujasse day
#Kui day on võrdne sõnaga "tööpäev", siis väljasta ekraanile: "Ma lähen magama, head ööd"
#Muidugi, kui day on võrdne sõnaga "puhkepäev", siis väljasta ekraanile: "Veel üks osa Netflixist"
#Muidugi (kui sisestus ei olnud õige), siis väljasta ekraanile: "vale väärtus".
#Lõpeta programm.

""" day = input("mis päev on homme? (tööpäev/puhkepäev):")

if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("veel üks osa netflixist")
else:
    print("Vale väärtus") """

""" #Finantsnõustaja

print("Tere tulemast programmi 'finantsnõustaja'!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

Money =int(input("Kui palju raha sul on praegu?"))


if Money < 2500:
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif Money == 2500:
    print("Palju õnne, saad osta uue iphone 17 Pro sularahas!")
else:
    print("Saad osta iphone 17 Pro ja veel jääb raha üle.") """

#sammulugeja

goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))

percent = (steps/goal) *100

print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent <75:
    print("Tubli, oled peaaegu kohal!")
elif print < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled oma eesmärgi täitnud!")








