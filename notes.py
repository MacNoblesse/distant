def enregistrer_note(note):
    with open("notes.txt", "a") as fichier:
        fichier.write(str(note) + "\n")

def lire_notes():
    with open("notes.txt", "r") as fichier:
        contenu = fichier.read().splitlines()
        print(contenu)
    
enregistrer_note(10)
enregistrer_note(13)
print (lire_notes())