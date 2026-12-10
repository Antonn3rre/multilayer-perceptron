def forward(poids, biais, batch):
    
    value = batch
# boucle avec le nb de biais (indique le nb de layers):
    for i in len(biais) - 1:
        # calcul, lequel ?
        somme = value * poids[i] + biais[i]
        reponse = fonction d'activation (somme) # attention fonction d activation differente selon la couche
        # stocker dans tableau des reponses [i], on recupere valeur entrée, result avant activation et apres activation
        historique[i] = (value, somme, reponse)
        value = reponse

    return value # prediction

def loss_calc(predicition, batchs_answer):
    # effectuer calcul Binary Cross-Entropy (entropie croisée binaire)


def backward(historique, ...):
    i = len(biais) - 1

    for enumerate(i):





def training:

    # decoupe en mini batchs
    mini_batchs = tableau de tableaux ?

    for enumerate(len(mini_batchs)):
        prediction = forward()
        loss_calc(predicition)
        backward()
        update_values()



def main():
    # Ouverture db ( 'database_train.csv')
    # Recupere 2 tableaux, un avec id et colonnes, l'autre avec id et reponse

    # Initialisation listes (biais et poids)

    # Boucle de x essais
    for x in nb_essais :
        shuffle_db() # mv les lignes (des 2 tableaux)
        training()
        # Si on veut on peut garder en memoire la valeur des loss de chaque mini batch et afficher sa moyenne / epoque pour voir si l'erreur fait bien une diminution

    # Recuperer listes des poids et biais et ecrire dans un fichier que le test utilisera


