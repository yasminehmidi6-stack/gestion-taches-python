taches = []
def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")
def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        print("\n--- Liste des tâches ---")
        for i in range(len(taches)):
            print(i + 1, "-", taches[i])
def rechercher_tache():
    mot = input("Donner le mot a rechercher : ")

    if mot == "":
        print("Mot obligatoire")
    else:
        trouve = False

        for i in range(len(taches)):
            if mot.lower() in taches[i].lower():
                print(i + 1, "-", taches[i])
                trouve = True

        if trouve == False:
            print("Tache introuvable")
# Programme principal
choix = -1
while choix != 0:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Erreur : choix invalide.")
