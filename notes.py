def enregistrer_note(note):
    with open("notes.txt", "a") as fichier:
        fichier.write(str(note) + "\n")

def lire_notes():
    with open("notes.txt", "r") as fichier:
        return fichier.readlines()
    
enregistrer_note(15)
enregistrer_note(18)
print (lire_notes())