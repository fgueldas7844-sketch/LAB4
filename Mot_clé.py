mot_clé="stop"
message=""
while message.lower() != mot_clé:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.strip() != "" and message.lower() != mot_clé:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")