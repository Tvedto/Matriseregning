#program som bytter kolonner og rader i en matrise
import random

def lag_matrise(antall_rader, antall_kolonner):
    matrise = []
    while antall_rader > 0: 
        rad = []
        
        for kolonne in range(antall_kolonner):   
            tall = random.randint(-10,10)         
            rad.append(tall)

        matrise.append(rad)
        antall_rader -= 1

    for rad in matrise:
        print(rad)
    return matrise

matrise_1 = lag_matrise(4,2)

def roter_matrise(matrise):
    ny_matrise = []
    
    for kolonne in range(len(matrise[0])):
        ny_rad = []
        for rad in matrise: 
            ny_rad.append(rad[kolonne])
        ny_matrise.append(ny_rad)

    return ny_matrise

matrise_2 = roter_matrise(matrise_1)

print()
for rad in matrise_2:
    print(rad)



def matrisemultiplikasjon(matrise_1, matrise_2):
    #form A_mxn * B_nxp = Cmxp (matrise_1 = A, matrise_2 = B)
    #produktet får radene til matrise A og kolonnene til matrise B
    m = len(matrise_1) #antall rader i A
    n = len(matrise_1[0]) #antall kolonner i A, antall rader i B
    p = len(matrise_2[0]) #antall kolonner i B

    ny_matrise = []
    for rad_A in range(m): #gå gjennom radene i matrise A
        ny_rad = []
        for kolonne_B in range(p): #går gjennom kolonnene i matrise B
            verdi = 0
            for kolonne_A in range(n): #går gjennom radene i matrise B, (kolonnene i matrise A)
                verdi += matrise_1[rad_A][kolonne_A] * matrise_2[kolonne_A][kolonne_B]
            ny_rad.append(verdi)
        ny_matrise.append(ny_rad)
    
    return ny_matrise

matrise_3 = matrisemultiplikasjon(matrise_1, matrise_2)


print()
for rad in matrise_3:
    print(rad)


                



