
print("=== Gestionnaire de notes ===")

notes = []

while True:
    saisie = input("Entrez une note (ou 'fin' pour terminer) : ")
    if saisie == "fin":
        break
    notes.append(float(saisie))

print("Vos notes :", notes)