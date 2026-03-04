def ajouter_notes(note):
    with open ("pronotes.txt", "a") as fichier:
        fichier.write(str(note))

def moyenne_notes():
    cpt = 0
    with open ("pronotes", "r") as fichier:
        listeNotes = fichier.read().splitlines() 
        somme = sum(listeNotes)
        for note in listeNotes:
            cpt = cpt + 1
        moyenne = somme / cpt
    return moyenne
