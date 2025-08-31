# Exercice 1 - Manipulation de Données avec Pandas
# Écris un programme qui :

# Charge le fichier CSV "titanic.csv" (ou tout jeu de données similaire).

# Calcule le nombre d’hommes et de femmes à bord.

# Calcule le taux de survie par sexe.

# Affiche un tableau des résultats.

import pandas as pd 
nombrepersonne = 0
nombreHomme = 0
nombreFemme = 0
url = "https://raw.githubusercontent.com/pandas-dev/pandas/master/doc/data/titanic.csv"
titanic = pd.io.parsers.read_csv(url, header= None)
# titanic = pd.read_csv("titanic.csv") Premiere methode moins pratique car tu dois telecharger le fichier


# print(titanic)
# titanic.info() Pour voir les informations Concernant
# titanic.head() pour voir le premiere 4 5 Lignes
print(titanic.loc[233])

# i = 0

# while i<titanic.Sex.Lenth-1 :
#  if titanic.Sex !="" :
#   nombrepersonne+=1

# print(nombrepersonne)