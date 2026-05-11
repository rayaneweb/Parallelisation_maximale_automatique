import threading
import matplotlib.pyplot as plt
import random
import matplotlib.patches as mpatches
import time


class Task:
    def __init__(self):
        self.name = ""
        self.reads = []
        self.writes = []
        self.run = None


class TaskSystem:
    def __init__(self, tasks, dependencies):
        self._validerEntrees(tasks, dependencies)
        self.tasks = {}
        for t in tasks:
            self.tasks[t.name] = t

        self.dependencies = dependencies
        self.maxDependencies = self.computeMaxPar()

    def interfere(self, t1, t2):
        w1 = set(t1.writes)
        r1 = set(t1.reads)
        w2 = set(t2.writes)
        r2 = set(t2.reads)

        if w1 & r2:
            return True
        if r1 & w2:
            return True
        if w1 & w2:
            return True

        return False

    def computeMaxPar(self):
        maxDep = {}

        for nom, predecesseurs in self.dependencies.items():
            maxDep[nom] = []
            for pred in predecesseurs:
                t1 = self.tasks[pred]
                t2 = self.tasks[nom]
                if self.interfere(t1, t2):
                    maxDep[nom].append(pred)

        return maxDep

    def getDependencies(self, nom):
        return self.maxDependencies[nom]

    def runSeq(self):
        restant = {nom: list(deps) for nom, deps in self.maxDependencies.items()}

        while restant:
            prets = [nom for nom, deps in restant.items() if not deps]

            if not prets:
                print("Erreur : cycle détecté !")
                return

            for nom in prets:
                self.tasks[nom].run()
                print(f"Tache {nom} executee")
                del restant[nom]

            for deps in restant.values():
                deps[:] = [d for d in deps if d not in prets]

    def run(self):
        restant = {nom: list(deps) for nom, deps in self.maxDependencies.items()}

        while restant:
            prets = [nom for nom, deps in restant.items() if deps == []]

            if not prets:
                print("Erreur : cycle détecté !")
                return

            threads = []
            for nom in prets:
                t = threading.Thread(target=self.tasks[nom].run)
                threads.append(t)
                t.start()

            for t in threads:
                t.join()

            print(f"Tâches exécutées en parallèle : {prets}")

            for nom in prets:
                del restant[nom]
            for nom in restant:
                restant[nom] = [d for d in restant[nom] if d not in prets]

    def draw(self):
        fig, ax = plt.subplots()
        ax.axis("off")

        niveaux = {}
        restant = {nom: list(deps) for nom, deps in self.maxDependencies.items()}
        niveau = 0

        while restant:
            prets = [nom for nom, deps in restant.items() if deps == []]
            for nom in prets:
                niveaux[nom] = niveau
                del restant[nom]
            for nom in restant:
                restant[nom] = [d for d in restant[nom] if d not in prets]
            niveau += 1

        positions = {}
        compteur = {}
        for nom, niv in niveaux.items():
            compteur[niv] = compteur.get(niv, 0) + 1

        compte_actuel = {}
        for nom, niv in niveaux.items():
            compte_actuel[niv] = compte_actuel.get(niv, 0)
            x = (compte_actuel[niv] - compteur[niv] / 2) * 2
            y = -niv * 2
            positions[nom] = (x, y)
            compte_actuel[niv] += 1

        for nom, deps in self.maxDependencies.items():
            for dep in deps:
                x1, y1 = positions[dep]
                x2, y2 = positions[nom]
                ax.annotate(
                    "",
                    xy=(x2, y2),
                    xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="black"),
                )

        for nom, (x, y) in positions.items():
            circle = plt.Circle((x, y), 0.5, color="lightblue", zorder=3)
            ax.add_patch(circle)
            ax.text(x, y, nom, ha="center", va="center", zorder=4)

        ax.autoscale()
        plt.title("Graphe de précédence maximal")
        plt.show()

    def detTestRnd(self, globs, nb_tests=10):
        variables = set()
        for t in self.tasks.values():
            variables.update(t.reads)
            variables.update(t.writes)

        deterministe = True

        for i in range(nb_tests):
            valeurs_depart = {}
            for var in variables:
                valeurs_depart[var] = random.randint(0, 100)

            for var, val in valeurs_depart.items():
                globs[var] = val
            self.run()
            resultat1 = {var: globs[var] for var in variables}

            for var, val in valeurs_depart.items():
                globs[var] = val
            self.run()
            resultat2 = {var: globs[var] for var in variables}

            if resultat1 != resultat2:
                print(f"Test {i + 1} : NON déterministe !")
                deterministe = False
            else:
                print(f"Test {i + 1} : OK")

        if deterministe:
            print("Le système est déterministe ")
        else:
            print("Le système n'est PAS déterministe ")

    def parCost(self, nb=10):
        temps_seq = []
        for i in range(nb):
            debut = time.time()
            self.runSeq()
            fin = time.time()
            temps_seq.append(fin - debut)

        temps_par = []
        for i in range(nb):
            debut = time.time()
            self.run()
            fin = time.time()
            temps_par.append(fin - debut)

        moy_seq = sum(temps_seq) / nb
        moy_par = sum(temps_par) / nb

        print(f"Temps moyen séquentiel : {moy_seq:.6f} secondes")
        print(f"Temps moyen parallèle  : {moy_par:.6f} secondes")

        if moy_par < moy_seq:
            print(" Le parallèle est plus rapide !")
        else:
            print(" Le séquentiel est plus rapide (tâches trop courtes)")

    def _validerEntrees(self, tasks, dependencies):
        noms = [t.name for t in tasks]

        # Vérification 1 : noms en double
        for nom in noms:
            if noms.count(nom) > 1:
                raise ValueError(
                    f"Erreur : le nom '{nom}' est utilisé plusieurs fois !"
                )

        for nom, deps in dependencies.items():
            if nom not in noms:
                raise ValueError(f"Erreur : la tâche '{nom}' n'existe pas !")
            for dep in deps:
                if dep not in noms:
                    raise ValueError(f"Erreur : la tâche '{dep}' n'existe pas !")

        def detecterCycle(nom, visites, en_cours):
            en_cours.add(nom)
            for dep in dependencies.get(nom, []):
                if dep in en_cours:
                    return True
                if dep not in visites:
                    if detecterCycle(dep, visites, en_cours):
                        return True
            en_cours.remove(nom)
            visites.add(nom)
            return False

        visites = set()
        for nom in noms:
            if nom not in visites:
                if detecterCycle(nom, visites, set()):
                    raise ValueError("Erreur : il y a un cycle dans les dépendances !")

        for i in range(len(noms)):
            for j in range(i + 1, len(noms)):
                t1 = next(t for t in tasks if t.name == noms[i])
                t2 = next(t for t in tasks if t.name == noms[j])

                w1 = set(t1.writes)
                r1 = set(t1.reads)
                w2 = set(t2.writes)
                r2 = set(t2.reads)

                interfere = bool(w1 & r2) or bool(r1 & w2) or bool(w1 & w2)

                if interfere:
                    deps_i = dependencies.get(noms[i], [])
                    deps_j = dependencies.get(noms[j], [])
                    ordre_defini = (noms[i] in deps_j) or (noms[j] in deps_i)

                    if not ordre_defini:
                        raise ValueError(
                            f"Système indéterminé : '{noms[i]}' et '{noms[j]}' "
                            f"s'interfèrent mais aucun ordre n'est défini !"
                        )
