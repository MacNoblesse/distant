def ajouter_notes(note):
    with open ("pronotes.txt", "a") as fichier:
        fichier.write(str(note) + "\n")

def lire_note():
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines()
        print(listeNotes)

def moyenne_notes():
    lire_note()
    cpt = 0
    notesEntier = []
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines() 
        for note in listeNotes:
            notesEntier.append(int(note))
        somme = sum(notesEntier)
        moyenne = somme / len(notesEntier)
    return moyenne

def meilleure_note():
    lire_note()
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines()
        bestNote = listeNotes[0]
        for note in listeNotes:
            if note > bestNote:
                bestNote = note
    return bestNote

def pire_note():
    lire_note()
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines()
        worstNote = listeNotes[0]
        for note in listeNotes:
            if note < worstNote:
                worstNote = note
    return worstNote

ajouter_notes(15)
ajouter_notes(12)
ajouter_notes(14)
ajouter_notes(5)
print(f" La moyenne est de : {moyenne_notes()}")
print(f"La pire note est : {pire_note()}")
print(f"la meilleure note est : {meilleure_note()}")