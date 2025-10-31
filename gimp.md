<file name=0 path=/Users/errabhii/Documents/uartois/GP/software-architecture/gimp.md># GIMP(GNU Image Manipulation Program)

- *Er Rabhi Ilies*
- *Ouzani Mohamed*
- *Berrah Yacine*
- *Oulamara Amayas*

[GIMP](https://gitlab.gnome.org/GNOME/gimp)

## Context

- C'est un logiciel libre de retouche, de composition et de création d’images numériques.
    - Il permet d’éditer des photos, de créer des dessins, de réaliser des montages ou encore de produire des éléments graphiques pour le web et l’impression. [source](https://www.gimp.org/downloads)
    - C’est l’alternative libre et open source à Adobe Photoshop.
    - GIMP est utilisé aussi bien par des graphistes, photographes, illustrateurs que des développeurs pour le traitement d’images.
- C'est principalement écrit en langage C,il y aussi Python, Scheme, Script-Fu, Perl
    - Voici l'interface graphique : GTK (GIMP Toolkit)
    - Voici les plateformes supportées : Windows, macOS, Linux
    [source1](https://www.gimp.org/docs/python/index.html)[source2](https://fr.wikipedia.org/wiki/GDK)[source3](https://www.gimp.org/downloads)
- pas renseigné
- GIMP a été largement adopté par des professionnels et des créateurs indépendants. Par exemple, Carl Hermansen, un designer et gestionnaire d’entreprise, partagé comment GIMP lui a permis de créer du matériel graphique pour des marques, des publicités sur les réseaux sociaux, des logos, des bannières, des sites web, des vêtements, des planches de skate, des albums photo, des plans d’étage, des affiches d’événements, des cartes de visite, des portfolios, des coupons, des panneaux “ouvert/fermé”, et bien plus encore.  
Il souligne que GIMP lui a permis de rester créatif tout en équilibrant son travail en entreprise, et qu’il a pu transformer ses intérêts artistiques en un revenu, un pas qu’il n’aurait probablement pas franchi s’il avait dû acheter un MacBook et la suite Adobe complète.  
Il attribue également à GIMP l’ouverture du monde du logiciel libre pour lui, malgré l’absence de formation en informatique ou en programmation. Il a même animé des tutoriels de base sur GIMP pour ses amis, dont un agent immobilier cherchant à améliorer sa présence sur les réseaux sociaux, un coordinateur d’événements pour Engineers Without Borders, et un responsable de magasin de détail qui l’utilise quotidiennement pour mettre à jour les informations et les cartes de produits. [source](https://opensource.com/article/17/6/gimp-10-ways)

## Stakeholders

- **Qui a initié le projet ?**  
    Le projet a été initié en **1995** par **Spencer Kimball** et **Peter Mattis**, deux étudiants de l’**Université de Californie à Berkeley**.  
    Ils ont créé GIMP comme une alternative libre et open source aux logiciels de retouche d’images commerciaux tels qu’Adobe Photoshop.  
    Le projet est ensuite devenu partie du **projet GNU**, et est officiellement connu sous le nom de **GNU Image Manipulation Program**.

- **Qui sont les principaux contributeurs actuels ?**  
    Les principaux contributeurs sont des développeurs bénévoles et membres de l’**équipe de développement GIMP**, ainsi que des membres de la **Fondation GNOME** et du **projet GNU** qui soutiennent l’infrastructure et la gouvernance.  
    Contributeurs notables de longue date :  
        - **Michael Natterer (mitch)** — Développeur principal et mainteneur.  
        - **Jehan Pagès** — Développeur principal et coordinateur du projet.  
        - **Øyvind Kolås** — Développeur de la bibliothèque **GEGL**, utilisée comme moteur de traitement d’images de GIMP.  

- **Qui sont les principaux utilisateurs ?**  
    Les principaux utilisateurs sont :  
        - **Graphistes et artistes numériques** utilisant GIMP pour la retouche photo et la création artistique.  
        - **Photographes** pour la retouche et la correction des couleurs.  
        - **Concepteurs web** pour créer des icônes et des graphismes pour sites web.  
        - **Enseignants et étudiants** qui utilisent GIMP comme outil gratuit d’apprentissage.  
        - **Passionnés de logiciels libres** soutenant l’écosystème open source.  

- **Comment la communauté est-elle organisée ? (forums, listes de diffusion, site web, etc)**  
    La communauté GIMP est mondiale et ouverte, organisée via plusieurs plateformes en ligne :  
        - **Site officiel :** [https://www.gimp.org/](https://www.gimp.org/) — pour les téléchargements, la documentation et les actualités.  
        - **Plateforme de développement (GitLab) :** [https://gitlab.gnome.org/GNOME/gimp](https://gitlab.gnome.org/GNOME/gimp) — héberge le code source, le suivi des problèmes et les *merge requests*.  
        - **Listes de diffusion :** pour les développeurs, les utilisateurs et les contributeurs à la documentation.  
        - **IRC / Chat :** canaux `#gimp` et `#gimp-dev` sur **Libera.Chat** pour les discussions en temps réel.  
        - **Forums et réseaux sociaux :** GIMP Chat, Reddit, Mastodon et Twitter pour partager des créations, des retours et de l’aide.  
    La communauté travaille de manière collaborative et transparente, et accueille les contributions de tous à travers le monde

## Evolution of the project

- Project timeline (with key dates)
- Evolution of the source code (using sites like [openhub](https://www.openhub.net))
- Main technical changes over time
- Main functional changes over time

## Software name

> This work assumes that the open source software is also
> openly developed, which means that the software under development,
> the current issues, ideally the road map, are available to anybody
> interested (so the project is hosted on a platform such as github or gitlab).

*name of the students working on that analysis.*

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

- How long is the development cycle between releases? Can the project dev process be considered as agile? Why?
- Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc).
- Who decides what's in a release?
- Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc. 
Was it easy to contribute?*
