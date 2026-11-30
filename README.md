# Optimisation par Essaim de Particules (PSO)

Implémentation en Python de l'algorithme PSO pour maximiser la fonction :

```
f(x) = -x² + 4x,   x ∈ [-5, 5]
```

L'optimum théorique est atteint en **x = 2**, avec **f(2) = 4**.

## Contenu

| Fichier | Description |
|---|---|
| `pso.py` | Code source de l'algorithme PSO |

## Prérequis

- Python 3.8 ou supérieur
- Aucune bibliothèque externe (seul le module standard `random` est utilisé)

## Exécution

```bash
python pso.py
```

## Paramètres

| Paramètre | Valeur | Rôle |
|---|---|---|
| `C1` | 0.8 | Inertie |
| `C2` | 2.0 | Accélération cognitive (vers `pbest`) |
| `C3` | 2.0 | Accélération sociale (vers `gbest`) |
| `VMAX` | 10.0 | Vitesse maximale |
| `XMIN`, `XMAX` | -5, 5 | Bornes de l'espace de recherche |

## Fonctions

- `f(x)` : fonction objectif à maximiser.
- `init(n, x_init=None)` : génère n particules (positions et vitesses aléatoires), puis calcule `pbest` et `gbest`. Si `x_init` est fourni, les vitesses initiales sont nulles. Complexité : Θ(n).
- `pso(n, tmax, x_init, verbose)` : algorithme complet. Complexité : O(tmax · n).

## Équations de mise à jour

```
v_i ← C1·v_i + C2·r1·(pbest_i − x_i) + C3·r2·(gbest − x_i)
x_i ← x_i + v_i
```

avec r1, r2 tirés aléatoirement dans [0, 1].

## Exemple de sortie

```
pbest initiaux : [2, 4, -1] | gbest : 2
Iter   1 | x = [2.0, 2.651, -0.573] | gbest = 2.0000 | f(gbest) = 4.0000
x = 2.00002, f(x) = 4.00000
```

![Capture de l'exécution](<img width="1372" height="221" alt="image" src="https://github.com/user-attachments/assets/f1531209-43e4-47b0-bbaa-3f3036fd604e" />
)

- La première partie correspond à la question 1 de l'exercice : départ avec x = [2, 4, -1] et des vitesses nulles.
- La seconde partie correspond à la question 2 : n = 20 particules aléatoires sur 100 itérations. L'essaim converge vers l'optimum x ≈ 2.

Les valeurs peuvent varier d'une exécution à l'autre, car les tirages sont aléatoires.

## Utilisation dans un autre script

```python
from pso import pso

meilleur_x, meilleur_f = pso(n=30, tmax=200)
print(meilleur_x, meilleur_f)
```
