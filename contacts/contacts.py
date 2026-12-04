
import json
Fichier="contacts.json"
def charger():
    try:
        with open(Fichier,"r",encoding= "utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
def sauvgarder():
    with open(Fichier, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensureascii= False, index=2)

contacts=charger()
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
def supprimer(nom):
    for i in contacts:
        if i["nom"].lower() == nom.lower():
            contacts.remove(i)
            break
while True:
    print("------Menu----")
    print("tapper une choix: 1-Ajouter  2-Afficher  3-Supprimer   4-chercher  5-Quitter")
    rep= input("votre choix: ")
    match rep:
        case "1":
            aj1 = input("Nom: ")
            aj2 = input("Telephone: ")
            ajouter(aj1, aj2)
        case "2":
            affichage()
        case "3":
            sup= input("nom: ")
            supprimer(sup)
        case "4":
            cher= input("nom: ")
            print(cherche(cher))
        case "5":
            break
        case _:
            print("choix invalid")

