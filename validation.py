seuil=10
try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)
if note < 0 or note > 20 :
    print("erreur! note hors plage")
elif note < 8:
    print("réfusé")
elif note < seuil:
    print("rattrapage")
else:
    print("Admis")
    if note <= 12:
        print("mention:passable")
    elif note <= 14:
        print("mention:assez bien")
    elif note <= 16:
        print("mention:bien")
    elif note > 16:
        print("mention:trés bien")  
