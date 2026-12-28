seuil = 10
notes = []
compteur = 0

while compteur < 10 :
    entree = input("Entrez une note ou 'stop' : ").strip()
    if entree.lower() == "stop":
        break
    try:
        note = float(entree)
        notes.append(note)
    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")
    compteur += 1

for index, note in enumerate(notes, start=1):
    statut = "Admis" if note >= seuil else "Refusé"
    print(f"Étudiant {index} : note {note} → {statut}")
if len(notes) > 0:
    moyenne=sum(notes)/len(notes)
    print("moyenne générale de la classe :",moyenne)