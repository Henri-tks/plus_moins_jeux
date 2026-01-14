import math
 
age = 27
legalAgeByCountry= {"fr":18,"us":21}
languageByCountry = {"fr":"francais","es":"espagnol","be":["neerlandais","francais"],"us":"anglais","au":"anglais","ne":"neerlandais"}
countryByLangage = {}
tempCountry = []
allLanguage = []
'''
#creation d'une fonction qui compare l'age à l'age de majorité dans un certain pays
def NightClubCheck(currentCountry,age):
    if(age>= legalAgeByCountry[currentCountry]):
        print("on peut rentrer a ",i," ans en ",currentCountry)
 
#boucle le meme nombre que l'age que vous avez
for i in range(age+1):
    NightClubCheck("fr",i)
 
    NightClubCheck("us",i)
'''
for country in languageByCountry:
 
    #print(country, " parle en ", languageByCountry[country])
    try:
        allLanguage.index(languageByCountry[country])
    except:
        allLanguage.append(languageByCountry[country])
 
for langage in allLanguage:
    if(type(langage) == list):
        allLanguage.remove(langage)
       
       
#toutes les langues
for langage in allLanguage:
    tempCountry = []
    #tous les pays
    for country in languageByCountry:
        #check si langue du pays est unique
        if(type(languageByCountry[country]) == str):
            #check si langue du pays = langue à l'etat actuel de la boucle (l.33)
            if(languageByCountry[country] == langage):
                #ajoute ce pays à une liste
                tempCountry.append(country)
        #si ce pays parle plusieur langues
        else:
            #pour chaque
            for l in languageByCountry[country]:
                #on ajoute le pays à une variable temp si langue du pays = langue à l'etat actuel de la boucle (l.33)
                if( l == langage):
                    tempCountry.append(country)  
                    #print(l," ",country)
 
    countryByLangage[langage] = tempCountry
   
#affichage du dict des pays par langue qu'ils parlent
print(countryByLangage)
 
#mise en forme : les langues parlez par un seul pays
for l in countryByLangage:
    if(len(countryByLangage[l]) == 1):
        #convertion en valeur unique
        countryByLangage[l] = countryByLangage[l][0]
 
print(countryByLangage)