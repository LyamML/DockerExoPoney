# Sujet Docker

Vous disposez au sein de ce dépôt, dans un dossier `src` un projet réalisé en python.
Il est attendu à ce que vous parveniez à le conteneuriser via Docker. 

## Exercice sur un Dockerfile
Implémentez le Dockerfile associé au besoin suivant. Vous devez respecter les bonnes pratiques de conception.

Votre Dockerfile devra obligatoirement contenir les éléments suivants :

- Choisir une image de base adaptée à Python 3.12.
- Définir un répertoire de travail dans le conteneur.
- Copier le fichier requirements.txt.
- Installer les dépendances Python ( pip install -r requirements.txt)
- Copier le code source de l'application. ( présent dans le dossier src)
- Déclarer le port d'écoute de l'application (5000).
- Définir la commande de démarrage du conteneur ( python main.py ).


### BONUS : Envoyez votre projet sur Docker Hub. 
Faites le nécessaire afin que votre image générée soit téléchargeable directement via le docker hub ( docker push ) avec le tag v1.

## Exercice sur Docker compose
Implémentez un fichier compose.yml.
Ce dernier doit : 

- Faire appel à votre image précédente. Soit en chargeant le fichier Dockerfile soit en utilisant l'image présente sur le docker hub
- Faire appel à un service de mariadb afin de stocker les données de votre application. 
- Les identifiants pour la base de données sont présents dans le fichier .env
- Les deux services ( python et mariadb ) doivent être sur un réseau permettant de communiquer l'un envers l'autre
- Ajouter un service de uptime-kuma permettant de monitorer les deux services préalables..
- Le port de uptime-kuma doit être redigiré vers le port 8080
- Le port de votre application python doit être redirigé vers le port 80
- Assurez-vous de configurer correctement les différents services afin de pouvoir réaliser les sauvegardes appropriées.

## Livrez votre dépôt à votre formateur. 
Le livrable fourni doit : 
- respecter les bonnes pratiques de docker
- contenir aucun fichier superflu

Ce livrable peut être réalisé par le biais d'un lien vers un dépôt git, ou simplement un fichier zip contenant les fichiers nécessaires. 