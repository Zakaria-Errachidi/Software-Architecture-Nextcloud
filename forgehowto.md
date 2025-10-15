# Comment utiliser la forge de l'Artois (instance locale de Gitlab)

## Création du projet sur la forge

Un outil indispensable pour un développeur est le gestionnaire de code. Il s'agit d'un outil qui permet de gérer les différentes versions des fichiers d'un projet. Dans notre cas, il s'agira avant tout de code source, mais l'on peut aussi gérer des fichiers de configuration, de la documentation, etc.

Nous allons utiliser plus précisément le gestionnaire de version distribué `git`. Cet outil, créé à la base par Linux Torvald pour gérer le code du noyau Linux, est devenu l'outil de choix d'un grand nombre de développeurs de part sa simplicité d'utilisation et sa puissance.

Nous apprendrons le fonctionnement de git au fur et à mesure des semaines. Voici pour l'instant les commandes de base que vous allez utiliser sur votre **dépôt local** : 

* ```git init``` permet de créer un dépôt git local dans le répertoire courant. Cette commande est utilisée pour chaque nouveau projet qui doit être géré par git. Le dépôt est local à votre machine, et ne nécessite ni accès internet ni serveur particulier pour fonctionner.
* ```git add file/dir``` permet d'ajouter un fichier ou un répertoire particulier dans le dépôt local. 
* ```git commit -a``` permet d'enregistrer les modifications courantes dans le dépôt local. 
* ```git stash``` permet de mettre les dernière modifications locales sur une pile et de revenir au dernier état sauvegardé.
* ```git stash apply``` permet d'appliquer les changements qui se trouvent sur le haut de la pile sur la copie de travail courante

L'intérêt d'un gestionnaire de version décentralisé comme ```git``` est que chaque développeur contient une copie complète du dépôt, ce qui lui permet d'être autonome.

Cependant, le travail à plusieurs sur un projet demande une mise en commun du travail accompli régulièrement. Il faut donc aussi un dépôt central qui sera synchronisé avec les dépôts locaux.

A l'université d'Artois, nous disposons d'une instance de l'outil Gitlab pour gérer des dépôts ```git``` centralisés. Il est disponible à l'adresse http://gitlab.univ-artois.fr/. Il est accessible à l'aide de vos identifiants ENT habituels.

![gitlabartois1](gitlab1.png)

La première étape pour ce projet est **que l'un des membres du groupe** duplique le projet [software-architecture](https://gitlab.univ-artois.fr/m1-2019-2020/software-architecture).

![SoftwareArchitecture](gitlab2.png)


Il faut ensuite inviter les autres membres du groupe pour ce projet. Cela se fait à l'aide du menu "Paramètres" et de l'onglet "Membres". **Seules les personnes qui se sont déjà connectées à la forge apparaissent dans la liste des membres.**

![gitlabartois4](gitlab3.png)

Pour un meilleur travail en équipe, on peut être prévenu par mail des modifications qui sont apportées au dépôt central. Cela se fait un via l'onglet "Intégrations" et le service "Email on push". Vous pouvez utiliser vos emails personnels plutôt que votre adresse universitaire si vous le souhaitez.

![gitlabartois5](gitlab4.png)

La première fois que vous utilisez git, il faut vous identifier auprès du client git en fournissant une adresse email et un nom :

```
$ git config --global user.email prenom_nom@ens.univ-artois.fr
$ git config --global user.name "Prenom Nom"
```

Lorsque vous êtes à la faculté des sciences, il faut indiquer à git que l'on utilise un proxy.

Il faut soit déclarer une variable d'environnement `https_proxy` :

```
export https_proxy=http://cache-etu.univ-artois.fr:3128
```

Cette solution est globale et indépendante de git. Elle est obtenue directement
sous Ubuntu si les serveurs mandataires sont correctement configurés.

L'autre solution est de définir le proxy dans la configuration de git.

```
$ git config --global http.proxy http://cache-etu.univ-artois.fr:3128
```

De plus, comme nous utilisons une connexion https, il faut augmenter la taille des messages HTTP :

```
$ git config --global http.postBuffer 524288000
```

Enfin, pour éviter de taper trop souvent votre mot de passe, vous pouvez indiquer à git de garder
vos identifiants dans un cache (pendant 15 minutes).

```
$ git config --global credential.helper cache
```

## Récupération d'un projet partagé dans Eclipse

Eclipse a un support intégré pour git. Il suffit d'importer votre projet à partir de l'espace de travail pour pouvoir travailler directement sur votre projet à l'aide d'Eclipse.

* Vérifier que le proxy est correctement déclaré sous Eclipse (rechercher "proxy" dans les préférences d'Eclipse).
* Copier l'URI HTTPS de votre projet dans le presse papier
* Faire `Import.../Projects from git/clone URI` : le contenu du presse papier doit être ajouté automatiquement aux champs du formulaire git. Renseigner les champs identifiant et mot de passe.
* Le dépot git doit maintenant se trouver dans votre répertoire personnel dans le répertoire `git`.

La décoration du projet doit être ```[git master]```.


##  Récupération d'un projet partagé "à la console"

Il suffit de se positionner dans le répertoire de travail et de taper la commande ```git clone https://gitlab.univ-artois.fr/<UN.LOGIN>/software-architecture.git```.

## Mise à jour du projet de groupe à partir du projet commun

```plantuml
top to bottom direction

node Gitlab {
  [gitlab]
  package Promo.git {
     [git] as rgit1
     database Promo
  }

  package Group.git { 
     [git] as rgit2
     database Group
  }

  [gitlab] -down- Promo.git 
  [gitlab] -left- Group.git
  rgit1 -down- Promo
  rgit2 -down- Group
}

node "Group Leader" {
   package "LocalGroup.git" {
     [git] as git1
     database "Group" as local
   } 

   git1 -- local
}

node "Group Member" {
   package "AnotherLocalGroup.git" {
     [git] as git2
     database Group as local2
   } 

   git2 -- local2
}

Promo --> Group : fork
Group ..> Promo : Merge Request

rgit2 --> git1 : clone, pull
rgit2 --> git2 : clone, pull

git1 --> rgit2 : push
git2 --> rgit2 : push

rgit1 --> git1 : pull upstream 
```

*Gitlab ne permet pas pour l'instant de mettre à jour un fork depuis l'interface web de l'application.
Cette étape doit être faite en ligne de commande, sur une copie locale du projet du groupe.
Cette fonctionnalité pourrait apparaître dans les prochains mois, et rendre cette étape inutile.*

Il faut déclarer sur la copie de travail locale une nouvelle source distante. Cela se fait à l'aide de la commande suivante :

```
$ git remote add upstream https://gitlab.univ-artois.fr/m1-2021-2022/software-architecture.git
```

Il vous suffira désormais d'utiliser les commandes suivantes pour MAJ votre projet chaque semaine.

```
$ git pull upstream main
```

Cette première commande met à jour la copie locale du projet de groupe avec les données du projet commun.

```
$ git push
```

Cette seconde commande partage la mise à jour avec les autres membres du groupe.

Globalement, les échanges se font de la manière suivante entre les dépôts locaux et le dépôt commun :

```plantuml
actor DLB
actor Relecteur
actor "Chef de groupe" as cdg
actor "Membre de groupe" as mdg
database Promo
database Group
database Local

cdg -> Promo : fork
create Group
Promo -> Group
mdg -> Group : clone
create Local
Group -> Local 
loop
  mdg -> Local : commit
end
Local -> Group : push

cdg -> Promo : MR
loop
    Relecteur -> Group : feedback
    mdg -> Group : commit
end
alt "MR acceptée"
    Group -> Promo : merge
else 
    DLB -> Promo : close
end

cdg -> Local : pull upstream
Local -> Promo : pull 
cdg -> Local : push
Local -> Group : push
```

# Générer le pdf localement

Afin de vérifier la bonne mise en page du projet, il est possible de générer localement le 
pdf en utilisant le script `./makebook.bash` à la racine du projet.



