contacts=[]
def ajouter(nom,telephone):
    contacts.append({"nom": nom , "telephone": telephone})
def affichage():
    for i in contacts:
        print(i["nom"], "__", i["telephone"])
def cherche(nom):
    for i in contacts:
        if i["nom"].lower() == nom.lower():
            return i
    return None
ajouter("sara","06367436532")
ajouter("youssouf", "0636484682")
affichage()
print(cherche("sara"))

    