# --- DONNÉES GLOBALES (Mauvaise structure) ---
ma_liste = []
urgent = False
message_erreur = ""

# --- FONCTIONS MAL CONÇUES ---

def ajouter_tache():
    global ma_liste, urgent
    tache = input("Entrez la tache : ")
    # On modifie une globale et on ajoute sans vérifier les doublons
    ma_liste.append(tache)
    
    # Gestion d'état confuse : on utilise une globale pour un état local
    if len(ma_liste) > 3:
        urgent = True
    print("Tache ajoutee !")

def afficher_tout():
    global ma_liste, urgent
    print("--- VOTRE LISTE ---")
    # Redondance dans l'affichage
    if len(ma_liste) == 0:
        print("La liste est vide")
    else:
        for item in ma_liste:
            print("- " + item)
    
    # La fonction d'affichage modifie aussi l'affichage selon une globale
    if urgent == True:
        print("ATTENTION : Trop de taches !")

def supprimer_tache():
    global ma_liste
    tache = input("Quelle tache supprimer ? ")
    # Le programme plante si la tâche n'existe pas (mauvaise gestion d'erreur)
    ma_liste.remove(tache)
    print("Tache supprimee.")

# --- LOGIQUE PRINCIPALE (Spaghetti) ---

print("Bienvenue dans votre gestionnaire")

# Le programme ne tourne pas en boucle, il s'arrête tout seul
ajouter_tache()
ajouter_tache()

# Copié-collé d'affichage
print("Voici vos taches :")
for item in ma_liste:
    print(item)

supprimer_tache()

# Encore du code redondant pour afficher
print("Voici vos taches :")
for item in ma_liste:
    print(item)
