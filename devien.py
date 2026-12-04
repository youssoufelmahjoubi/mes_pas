import random
secret = random.randint(1, 20)
essais = 0
print("J'ai choisi un nombre entre 1 et 20.")
while True:
    reponse = int(input("votre choix: "))
    essais=+1
    if reponse < secret:
        print("Trop petit")
    elif reponse > secret:
        print("Trop grand")
    else:
        print("Bravo ! Trouvé en", essais, "essais.")
        break