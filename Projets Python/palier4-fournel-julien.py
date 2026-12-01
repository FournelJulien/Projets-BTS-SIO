print("--- Parc actuel ---")
postes = ["GSB-PARIS-01", "GSB-LYON-02", "GSB-NANTES-03", "GSB-LILLE-04", "GSB-PARIS-05"]
compteur = 0
for poste in postes:
    compteur = compteur + 1
    print(compteur,":", poste)

print("Nombre total de postes: ", compteur)