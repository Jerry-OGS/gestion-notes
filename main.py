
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
    try:
        note = float(saisie.replace(",", "."))
    except ValueError:
        print("Erreur : entrez un nombre.")
        continue
    if 0 <= note <= 20:
        notes.append(note)
    else:
        print("Erreur : la note doit être entre 0 et 20.")

with open("notes.txt", "w") as fichier:
    for note in notes:
        fichier.write(str(note) + "\n")

print("Vos notes :", notes)

if notes:
    print("Moyenne :", sum(notes) / len(notes))
    print("Note la plus haute :", max(notes))
    print("Note la plus basse :", min(notes))