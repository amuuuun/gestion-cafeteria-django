PROJET PFA : GESTION DE CAFÉTÉRIA AVEC DJANGO
================================================

Technologies : Python, Django, SQLite, HTML/CSS/Bootstrap 5

FONCTIONNALITÉS INCLUSES
------------------------
1. Authentification : register, login, logout
2. Dashboard admin moderne
3. Gestion des produits : ajouter, modifier, supprimer
4. Gestion des catégories : boissons, snacks, plats, desserts
5. Gestion du stock avec alerte stock faible
6. Création des commandes
7. Calcul automatique du total
8. Historique des commandes
9. Statistiques simples : chiffre d’affaires, produits les plus vendus, stock faible
10. Design moderne responsive

INSTALLATION SUR WINDOWS POWERSHELL
-----------------------------------

1) Dézipper le projet dans :
C:\Users\ED\Desktop\py projects\gestion_cafeteria_complet

2) Ouvrir PowerShell dans le dossier du projet :
cd "C:\Users\ED\Desktop\py projects\gestion_cafeteria_complet"

3) Créer l'environnement virtuel :
python -m venv env

4) Activer l'environnement virtuel :
.\env\Scripts\activate

Si PowerShell bloque l'activation :
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\activate

5) Installer Django :
python -m pip install --upgrade pip
pip install -r requirements.txt

6) Créer la base de données :
python manage.py migrate

7) Ajouter les catégories + produits exemples :
python manage.py seed_data

8) Créer un compte admin Django :
python manage.py createsuperuser

9) Lancer le serveur :
python manage.py runserver

10) Ouvrir dans le navigateur :
http://127.0.0.1:8000/

PAGES IMPORTANTES
-----------------
Accueil : http://127.0.0.1:8000/
Inscription : http://127.0.0.1:8000/accounts/register/
Connexion : http://127.0.0.1:8000/accounts/login/
Dashboard : http://127.0.0.1:8000/dashboard/
Produits : http://127.0.0.1:8000/menu/products/
Catégories : http://127.0.0.1:8000/menu/categories/
Nouvelle commande : http://127.0.0.1:8000/orders/create/
Historique commandes : http://127.0.0.1:8000/orders/
Admin Django : http://127.0.0.1:8000/admin/

REMARQUE
--------
Le dossier env/ n'est pas inclus dans le ZIP. C'est normal.
Il faut le créer avec python -m venv env.
