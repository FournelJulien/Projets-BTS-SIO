print("--- Etat d'un Poste ---")
espace_libre = int(input("Espace libre sur le disque, en Go ? "))
age = int(input("Age du poste, en années ? "))

if espace_libre < 10:
    print("Etat: A NETTOYER, disque presque plein ")
elif age > 5:
    print("Etat: A REMPLACER, poste trop ancien ")
elif espace_libre < 50 or age > 3:
    print("Etat: A SURVEILLER")
else: 
    print("Etat: OK")