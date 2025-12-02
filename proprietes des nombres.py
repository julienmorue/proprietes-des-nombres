import math 

#Les nombres divisibles par l'addition de tous les chiffres qui composent ce nombre (ex : 12 est Harshard car 1+2=3 et 3 est un diviseur de 12)
def harshad(nombre):
    res = 0
    for i in range(len(str(nombre))):
        res += int(str(nombre)[i])
    if nombre > 10 :
        if nombre % res == 0 :
            #print(f"{nombre} % {res} = {nombre%res}")
            return "Harshad"
    
#Les nombres parfaits sont les nombres égaux à la somme de tous leurs diviseurs sauf lui-même (ex :6 car 1+2+3=6 ; 28 car 1+2+4+7+14=28)
def parfait(nombre):
    res = 0
    for i in range(1,int(round(nombre/2,0))+1):
        if nombre%i == 0:
            res+=i
    if res == nombre :
        return "Parfait"

#Les nombres premiers sont les nombres divisibles par aucun nombres entiers sauf 1 et lui-même (ex : 11 est premier car divisible uniquement par 1 et 11)
def premier(nombre):
    if nombre > 0 : 
        for i in range(2,nombre-1):
            if nombre%i==0:
                return 
        return "Premier"

#Les nombres uniformes sont les nombres composés d'un seul type de chiffre (ex : 3333 ; 22 ; 99999...)
def uniforme(nombre):
    n = list(str(nombre))
    if len(set(n)) == 1:
        return "Uniforme"

def triangulaire(nombre):
    x = 8 * nombre + 1
    racine = math.isqrt(x)
    if racine * racine == x:
        return "Triangulaire"

#Un nombre est dit carré (ou carré parfait) si sa racine carrée est égale à un nombre entier
#  (ex : 1 est carré car √1=1 ; 4 car √4=2 ; 9 car √9=3)
def carre(nombre):
    if math.sqrt(nombre) == int(math.sqrt(nombre)) :
        return "Carré"

def pentagonal(nombre):
    pass

#Un nombre est dit cubique (ou cube parfait) si sa racine cubique 2√ est égale à un nombre entier
def cube(nombre):
    if math.cbrt(nombre) == int(math.cbrt(nombre)):
        return "Cube"

#Un nombre est dit hypercubique (ou hypercube parfait) si sa racine hypercubique 3√ est égale à un nombre entier
def hypercube(nombre):
    if nombre ** (1/4) == int(nombre ** (1/4)) :
        return "Hypercube"

def pair_impair(nombre):
    if nombre % 2 == 0 : 
        return "Pair"
    else : 
        return "Impair"

tab_complet = []
tab_fonctions = [pair_impair, harshad, parfait, premier, uniforme, triangulaire, carre, cube, hypercube]



#print(tab_complet)
def get_tab_complet(deb, fin):
    for i in range(deb,fin):
        tab = [i]
        for x in range(len(tab_fonctions)):
            res = tab_fonctions[x](i)
            if res != None:
                tab.append(res)
        tab_complet.append(tab)


    for i in tab_complet[deb:fin] :
        print(f"\n{i[0]} ({i[1]}) :")
        for j in i[2:]:
            print(f"- {j}")

deb = int(input("Quel est le début de la plage de nombres à observer ?"))
fin = int(input("Quel est la fin de la plage de nombres à observer ?"))
get_tab_complet(deb, fin+1)

