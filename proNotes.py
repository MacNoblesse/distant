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
    with open ("pronotes.txt", "r") as fichier:
        listeNotes = fichier.read().splitlines() 
        somme = sum(listeNotes)
        for note in listeNotes:
            cpt = cpt + 1
        moyenne = somme / cpt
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