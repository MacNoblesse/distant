def ajouter_notes(note):
    with open ("pronotes.txt", "a") as fichier:
        fichier.write(str(note))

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
        bestNote = listeNotes[1]
        for note in listeNotes:
            if note > bestNote:
                bestNote = note
    return bestNote

def pire_note():
    lire_note()
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines()
        worstNote = listeNotes[1]
        for note in listeNotes:
            if note < worstNote:
                worstNote = note
    return worstNote

ajouter_notes(15)
ajouter_notes(12)
moyenne_notes()
pire_note()
meilleure_note()