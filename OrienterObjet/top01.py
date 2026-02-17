
import shutil
import os
from datetime import datetime
import json


class compte: 
    def __init__(self, nom, prenon, solde):
        self.nom = nom
        self.prenom = prenon
        self.solde = solde

    def deposer(self, montant): 
        self.solde += montant
    
    def retirer(self, montant):
        if self.solde >= montant:
            self.solde -= montant
        else:
            print("Solde insuffisant")
    def afficher(self):
        print(f"Nom: {self.nom}, Prenom: {self.prenom}, Solde: {self.solde}")


def securiser_compte(compte):
    def generate_password():
        import random
        import string
        return ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    password = generate_password()
    def verifier_password():
        attempt = input("Entrez le mot de passe pour accéder au compte: ")
        return attempt == password
    def connecter():
        if verifier_password():
            print("Accès autorisé")
            return compte
        else:
            print("Accès refusé")
            return None
    
def menu():
    print("1. Afficher le compte")
    print("2. Déposer de l'argent")
    print("3. Retirer de l'argent")
    print("4. Quitter")

def main():

    mon_compte = compte("Doe", "John", 1000)
    securiser_compte(mon_compte)
    while True:
        menu()
        choix = input("Choisissez une option: ")
        if choix == '1':
            mon_compte.afficher()
        elif choix == '2':
            montant = float(input("Entrez le montant à déposer: "))
            mon_compte.deposer(montant)
        elif choix == '3':
            montant = float(input("Entrez le montant à retirer: "))
            mon_compte.retirer(montant)
        elif choix == '4':
            print("Au revoir!")
            break
        else:
            print("Option invalide, veuillez réessayer.")


class BackupManager:
    def __init__(self, source_dir, backup_dir):
        self.source = source_dir
        self.backup_dir = backup_dir
        os.makedirs(backup_dir, exist_ok=True)
    
    def create_backup(self, name="auto"):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(self.backup_dir, f"backup_{name}_{timestamp}")
        shutil.copytree(self.source, backup_path)
        print(f"✓ Sauvegarde créée: {backup_path}")
    
    def list_backups(self):
        return sorted(os.listdir(self.backup_dir))

def sauvegarder_compte(compte):
    with open("compte.txt", "w") as f:
        f.write(f"{compte.nom},{compte.prenom},{compte.solde}")


main()