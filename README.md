# pere-noel-secret
Père Noël secret : probabilité qu'une personne tire son propre nom (simulation Python)
# Père Noël secret : qui se tire lui-même ?

Simulation en Python : si chaque participant tire un nom au hasard, quelle est la
probabilité qu'au moins une personne tire son propre nom ?

## Lancer le code
pip install numpy
python fichier_3.py

## Ce que fait le script
Pour 3, 5, 10 et 50 participants, il simule 100 000 tirages et affiche la part de
tirages « ratés » (au moins une personne tire son propre nom).

## Remarque
Le résultat se stabilise autour de 63 % dès quelques participants. Ce chiffre
correspond à 1 − 1/e, un résultat connu sur les permutations sans point fixe.
Il s'agit d'une simulation pédagogique ; les valeurs varient légèrement d'une
exécution à l'autre.
