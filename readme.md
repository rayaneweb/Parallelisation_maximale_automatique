#  MaxPar — Parallélisation Maximale Automatique

Projet réalisé dans le cadre du module de **Systèmes d’Exploitation** à l’Université d’Évry Paris-Saclay.

Cette bibliothèque Python permet de construire automatiquement un système de tâches à parallélisme maximal à partir :
- d’un ensemble de tâches,
- d’un graphe de précédence initial.

Le système détecte les interférences mémoire entre tâches grâce aux conditions de Bernstein et exécute automatiquement les tâches :
- séquentiellement,
- ou en parallèle avec des threads Python.

---

#  Objectif du projet

Le but du projet est de développer une bibliothèque capable de :

- construire automatiquement le graphe de parallélisme maximal ;
- détecter les dépendances entre tâches ;
- exécuter les tâches séquentiellement ;
- exécuter les tâches en parallèle ;
- vérifier le déterminisme ;
- afficher graphiquement le graphe de précédence ;
- comparer les performances séquentielles et parallèles.

---

#  Concepts utilisés

- Programmation parallèle
- Multi-threading
- Conditions de Bernstein
- Graphe de dépendances
- Synchronisation
- Déterminisme
- Ordonnancement de tâches
- Systèmes de tâches

---

#  Structure du projet

```bash
.
├── maxpar.py        # Bibliothèque principale
├── test.py          # Démonstration et tests
├── Dockerfile
├── README.md
└── .gitignore
```

---

#  Installation

## 1. Cloner le dépôt

```bash
git clone https://github.com/TON-USERNAME/maxpar.git
cd maxpar
```

---

## 2. Installer les dépendances

```bash
pip install matplotlib
```

---

#  Exécution

Lancer le fichier de test :

```bash
python test.py
```

---

#  Utilisation avec Docker

Le projet peut être exécuté dans un conteneur Docker grâce au fichier `Dockerfile`.

---


##  Construire l’image Docker

```bash
docker build -t maxpar .
```

---

## Lancer le conteneur

```bash
docker run maxpar
```

---

##  Ce que fait le conteneur

Le conteneur :

1. utilise l’image légère Python 3.11 ;
2. copie le projet dans `/app` ;
3. installe `matplotlib` ;
4. exécute automatiquement `test.py`.

---



#  Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3 | Langage principal |
| threading | Exécution parallèle |
| matplotlib | Visualisation graphique |
| random | Tests randomisés |
| time | Benchmarking |
| Docker | Conteneurisation |

---

#  Auteurs

- **Rayane AIT BRAHAM**  
- **Ouallam Lina**  
- **Benrabah Saleh**  
Licence 3 Informatique — Université d’Évry Paris-Saclay

Projet réalisé dans le cadre du module :
**Systèmes d’Exploitation**

---

# 📄 Licence

Projet académique / éducatif.