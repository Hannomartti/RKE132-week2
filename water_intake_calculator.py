#Alusta programmi
#küsi kasutajalt joodud klaaside arvu
#arvuta joodud milliliitrid klaaside arvuga, arvestades, et klaas on 250ml
#arvuta protsent
#Kui protsent < 50 siis
#väljasta "joo rohkem vett, keha vajab seda!"
#muidu kui protsent < 100 siis
#väljasta "Tubli, jätka samas vaimus!""
#Muidu
#väljasta "suurepärane, oled oma päevase eesmärgi täitnud!"
#Lõpeta programm



goal = 2000
klaasid = int(input("Mitu klaasi vett oled täna joonud?"))

joodud_ml= klaasid *250

percent = (joodud_ml/goal)*100

print(f"Oled täitnud {percent:.1f}% päevanormist.")

if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent <100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
