
print("=== Gestionnaire de notes ===")

notes = []

while True:
    saisie = input("Entrez une note (ou 'fin' pour terminer) : ")
    if saisie == "fin":
        break
    notes.append(float(saisie))

print("Vos notes :", notes)

if notes:
    print("Moyenne :", sum(notes) / len(notes))
    print("Note la plus haute :", max(notes))
    print("Note la plus basse :", min(notes))