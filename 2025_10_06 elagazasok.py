# kérjen be egy egész számot és döntse el, hogy páros vagy páratlan?

szam = int(input("Adjon meg egy egész számot:"))
if(szam % 2 == 0):
    print("páros")
else:
    print("páratlan")



szam2 = int(input("adjon meg egy masik szamot"))
if(szam != 0):
    if(szam2 != 0):
        rec = 1/szam
        rec2 = 1/szam2
        print(rec+rec2)

    else:
        print("a masodi szamnak nincs reciproka")
else:
    print("az elso szamnak nincs reciproka")

    if(szam != 0 and szam2 != 0):
            print(rec+rec2)
else: print("a ket szam valamelyik nulla")

#HF: bool algebra
#HF: kerjen be a felhasznalotol 3db szamot lehet tort is. ez a harom szam egy haromzog harom oldala
