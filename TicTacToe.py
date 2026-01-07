import sys
b="I     I"
a="------"
strich1="I  I  I"
strich2="I --- I"
feld1=0
feld2=0
feld3=0
feld4=0
feld5=0
feld6=0
feld7=0
feld8=0
feld9=0
ende=0

def belege(zuBelegenesFeld, besitzer):
    if zuBelegenesFeld=="1":
        global feld1
        if feld1==0:
            feld1=besitzer
    if zuBelegenesFeld=="2":
        global feld2
        if feld2==0:
            feld2=besitzer
    if zuBelegenesFeld=="3":
        global feld3
        if feld3==0:
            feld3=besitzer
    if zuBelegenesFeld=="4":
        global feld4
        if feld4==0:
            feld4=besitzer
    if zuBelegenesFeld=="5":
        global feld5
        if feld5==0:
            feld5=besitzer
    if zuBelegenesFeld=="6":
        global feld6
        if feld6==0:
            feld6=besitzer
    if zuBelegenesFeld=="7":
        global feld7
        if feld7==0:
            feld7=besitzer
    if zuBelegenesFeld=="8":
        global feld8
        if feld8==0:
            feld8=besitzer
    if zuBelegenesFeld=="9":
        global feld9
        if feld9==0:
            feld9=besitzer

def belegung(feldNummer):
    if feldNummer==1:
        return feld1
    if feldNummer==2:
        return feld2
    if feldNummer==3:
        return feld3
    if feldNummer==4:
        return feld4
    if feldNummer==5:
        return feld5
    if feldNummer==6:
        return feld6
    if feldNummer==7:
        return feld7
    if feldNummer==8:
        return feld8
    if feldNummer==9:
        return feld9

def schreiben(feldNummer, zeile):
    if zeile>1:
        if zeile<5:
            if belegung(feldNummer)==1:
                sys.stdout.write(strich1)
            else:
                if belegung(feldNummer)==2:
                    if zeile==3:
                        sys.stdout.write(strich2)
                    else:
                        sys.stdout.write(b)
                else:
                    sys.stdout.write(b)

        else:
            sys.stdout.write(b)
    else:
        sys.stdout.write(b)
    

def feld():
    feld=0
    felderNebenEinander=3
    feldHoehe=5
    felderUnterEinander=3
    print(a,a,a)
    while felderUnterEinander>0:
        while feldHoehe>0:
            while felderNebenEinander>0:
                feld=feld+1
                schreiben(feld, feldHoehe)
                felderNebenEinander=felderNebenEinander-1
            print()
            feldHoehe=feldHoehe-1
            felderNebenEinander=3
            if feldHoehe>0:
                feld=feld-3
        print(a, a, a)
        felderUnterEinander=felderUnterEinander-1
        feldHoehe=5

def sieg():
    global ende
    if ende==0:
        if feld1==feld2:
            if feld2==feld3:
                sieger(feld1)
        if feld1==feld5:
            if feld5==feld9:
                sieger(feld1)
        if feld1==feld4:
            if feld4==feld7:
                sieger(feld1)
        if feld2==feld5:
            if feld5==feld8:
                sieger(feld2)
        if feld3==feld5:
            if feld5==feld7:
                sieger(feld2)
        if feld3==feld6:
            if feld6==feld9:
                sieger(feld3)
        if feld4==feld5:
            if feld5==feld6:
                sieger(feld4)
        if feld7==feld8:
            if feld8==feld9:
                sieger(feld7)

def sieger(feldBesitzer):
    global ende
    if feldBesitzer==1:
        print("Spieler1 hat gewonnen!")
        ende=1
    if feldBesitzer==2:
        print("Spieler2 hat gewonnen!")
        ende=2

def TicTacToe():
    feld()
    global ende
    while ende<1:
        belege(input("Spieler1: Auf welches Feld möchtest du setzen? "),1)
        print()
        print()
        feld()
        sieg()
        if ende<1:
            print()
            print()
            belege(input("Spieler2: Auf welches Feld möchtest du setzen? "), 2)
            feld()
            sieg()

TicTacToe()
