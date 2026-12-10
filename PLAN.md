Phase 1 (Préparation des données):
- Nettoyage:
    - Inspecter types, colonnes inutiles et valeurs manquantes ; supprimer les colonnes inutiles.
    - Repérer les écarts importants par rapport à la médiane et juger si la valeur est impossible ou simplement rare/extrême.
- Encodage de la cible (M / B en chiffres)
- Séparation stratifiée Train / Test
- Gestion des valeurs manquantes : calculer la mediane sur train puis appliquer à toutes les valeurs manquantes
- Standardisation (calculée sur Train, appliquée sur Train et Test)


Perceptron: neurone, prend des valeurs entrée, leur applique des poids (lié aux connexions entre 2 neurones) et un biais (appartient à chaque neurone), passe le tout dans une fonction d'activation
Multilayer perceptron : le fait de faire passer ces resultats à d'autres neruones pour avoir plusieurs couches

On aura en entrée autant de neurones que de colonnes à utiliser dans le ds, et en sortie 1 neurone (de 0 à 1 à quel point c'est malin)

Plusieurs etapes dans l'entrainement :
- Forward : avec nos batchs on a un tableau, on le passe dans notre multilayer perceptron -> Pour chaque perceptron on fait le caclul avec poids et biais puis on passe dans la fonction d'activation. (A revoir : quel caclul faire, quelle fonction utiliser). Ca ressort de nouveaux tableaux jusqu'a la fin ou on a 1 perceptron sur la derniere layer, il aura le role de definir le reusltat 0 ou 1 pour chaque ligne
- Calcul du loss function: pour chaque ligne on regarde si le resultat est le meme ou non que ce qu'on a dans la db, ca nous donne une valeur entre 0 et 1
- Backward: avec cette valeur d'erreur on repart en arriere, pour chaque layer, chaque perceptron on regarde la difference entre les poids et le loss ?? Etape pas encore tres claire
- Update des poids: on update les poids et biais selon le resultat de l'etape precedente

Pour faire tout ça on doit deja definir des poids et biais pour chaque partie, aleéatoires 

On va avoir un tableau numpy de base qui sera lignes = nombres d'entrées pour ce batch, colonnes = nbe colonnes utilisees du dataset.
ON va definir 2 listes : poids et biais.
Si on a 1 layer interne, ca veut dire 2 entrée dans poids : entre entrée et layer interne, et layer interne et sortie
Pour les biais : 1 pour la layer interne, 1 pour la sortie
dans la layer interne on aura un certain nombre de neurones, chacun avec un biais. A voir conmbien on en met.


