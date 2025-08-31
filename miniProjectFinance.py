# Simulation Monte Carlo (basique)

# Simule 1000 fois le rendement d’un portefeuille :

# rendement = tirage aléatoire normal avec moyenne 5% et volatilité 10%.

# Calcule la probabilité que le portefeuille perde de l’argent (<0).


import numpy as np 
# prix = [100,200,350,220,325]

n_simulation = 1000
Moy = 0.05
volatilite = 0.10

rendement = np.random.normal( loc = Moy, scale = volatilite, size = 1000 )
pertes = np.sum(rendement<0)
probabilte = pertes/1000
print(pertes)
print("La probabilité que ton pourtefeuille perd de l'argent est de " + str(probabilte) )

# Petit projet finance

# Demande à l’utilisateur :

# Montant investi (ex : 1000 €)

# Taux d’intérêt annuel (ex : 5%)

# Durée en années (ex : 10)

# Calcule la valeur future avec intérêts composés :

MontantainvesirDebut = input("Quelle est le montant que tu veux investir ? ")
Montantaapres = int(MontantainvesirDebut)
interet = 0.08
interetCompose = 0
 
DureenAnnee = input("Combien d'années tu veux simuler ")

i = 0
while i < int(DureenAnnee) :
 interetCompose = Montantaapres*interet
 Montantaapres = Montantaapres + interetCompose 
 i+=1

 Montantaapres= int(Montantaapres)


print("T'es "+MontantainvesirDebut+"$"+" Apres "+ DureenAnnee+" annes seront "+str(Montantaapres)+"$")

