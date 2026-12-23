
import os

print("=== Gestionnaire de notes ===")

notes = []

if os.path.exists("notes.txt"):
    with open("notes.txt") as fichier:
        for ligne in fichier:
            notes.append(float(ligne))
    print("Notes déjà enregistrées :", notes)

while True:
    saisie = input("Entrez une note (ou 'fin' pour terminer) : ")
    if saisie == "fin":
        break
    notes.append(float(saisie))

with open("notes.txt", "w") as fichier:
    for note in notes:
        fichier.write(str(note) + "\n")

print("Vos notes :", notes)

if notes:
    print("Moyenne :", sum(notes) / len(notes))
    print("Note la plus haute :", max(notes))
    print("Note la plus basse :", min(notes))