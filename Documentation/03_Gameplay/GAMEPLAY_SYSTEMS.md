# Systèmes de jeu

Inventaire initial : déplacement, caméra, interaction, rencontres, capture, combat, progression, sauvegarde. Pour chaque système : règles de Cristal, adaptation proposée, données, dépendances, tests et état.

## Direction des combats

### Regles fondamentales

- Fidelite aux regles officielles de Pokemon Version Cristal.
- Combat au tour par tour selon les regles de la generation II.
- Conservation des statistiques, types, PP, priorites,
  alterations de statut et formules de calcul officielles.
- Aucun QTE, parade active ou esquive manuelle
  modifiant les regles originales.

### Presentation visuelle

- Mise en scene cinematographique inspiree d'Expedition 33.
- Combats integres aux environnements 3D.
- Pokemon et dresseurs animes pendant les combats.
- Choregraphies specifiques aux attaques.
- Cameras dynamiques.
- Reactions physiques aux impacts.
- Effets visuels elementaires et sonores.
- Qualite graphique cible : Palworld / AAA.

### Architecture

Le moteur de combat doit etre independant de sa
representation visuelle. Les animations representent
les resultats calcules par le moteur de combat.

Les outils et composants doivent etre reutilisables
pour les futurs prototypes.

