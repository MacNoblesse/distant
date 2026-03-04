def ajouter_notes(note):
    with open ("pronotes.txt", "a") as fichier:
        fichier.write(str(note))

