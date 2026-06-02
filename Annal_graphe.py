import networkx as nx
import matplotlib.pyplot as plt
import random 
import math
import community as community_louvain
import matplotlib.patches as mpatches
from itertools import combinations



def graphe_aleatoire(n,p):

    G=nx.Graph()
    for i in range(n):
        G.add_node(i)
    
    nombre_arrete=(n * (n - 1)) // 2
    compteur=-1
    while True:
        p_lien=random.random()
        if p_lien==0:
            p_lien=0.00001
        saut=int(math.log(p_lien) / math.log(1 - p)) + 1
        compteur+=saut 
        if compteur >= nombre_arrete:
            break
        u=int(n - 2 - math.floor(math.sqrt(-8 * compteur + 4 * n * (n - 1) - 7) / 2 - 0.5)) 
        v=int(compteur + u + 1 - (n * (n - 1) // 2) + ((n - u) * (n - u - 1) // 2))
        G.add_edge(u,v)



    return G

#-----------------------------------------------------------------------------------------------------

def tracer(i,fil): #fonction qui va tracer le chemin sur lequel i est lié selon la connexité du graphe G'
    chemin = []
    while fil[i]!=i : #  tant qu'on n' arrive pas au bout du chemin ajouter i à la liste chemin
        chemin.append(i)
        i=fil[i]    #on remonte

    for noeud in chemin:
        file[noeud]=i # met à jour le dictionnaire pour établir le chemin entre les noeuds trouver  dans chemin (liste)

    return i  # retourne le bout du chemin sur lequel i est connecté 

#---------------------------------------------------------------------------------------------

def relier(bout_noeud1, bout_noeud2, fil):

    if bout_noeud1!= bout_noeud2:
        fil[bout_noeud1]=bout_noeud2

#-----------------------------------------------------------------------------------------------

def normalisation(G): # fonction qui va normaliser G' en graphe connexe 
    
    fil = {}
    for i in range(n):
        fil[i]=i

    for noeud1,noeud2 in G.edges():
        relier(tracer(noeud1),tracer(noeud2),fil)

    for noeud in range(n - 1, 0, -1):

        noeud_precedent = noeud - 1
        bout_noeud = tracer(noeud, fil)
        bout_noeud_precedent = tracer(noeud_precedent, fil)

        if bout_noeud != bout_noeud_precedent: #établissement de la connexion 

            G.append((noeud, noeud_precedent))
            fil[bout_noeud] = bout_noeud_precedent # met à jour le dictionnaire


    return G

#---------------------------------------------------------------------------------------

def def GRAPHE_COMPLEMENTAIRE(G): # // fonction qui va retourner le graphe complémentaire de G


    G_inverse = {} # dictionnaire_vide()
    noeuds_G = set(G.keys()) # Liste_des_noeuds(G)

    for noeud in noeuds_G: 
      
        voisin = G[noeud]
        voisin_inverse = noeuds_G - voisin - {noeud}
        G_inverse[noeud] = voisin_inverse
          
    return G_inverse


# //***************************************************************************

def FIND_CLIQUE(G): # // fonction qui détecte les cliques de G

    G_inverse = GRAPHE_COMPLEMENTAIRE(G)
    couleur_utilise = {} # // dictionnaire qui contient les couleurs de chaque noeud de G_inverse
    noeuds = list(G_inverse.keys()) # liste_cle(G_inverse)

    for noeud in noeuds: 
        couleur_prise = set() # ensemble_vide()
        for voisin in G_inverse[noeud]:
        
            if voisin in couleur_utilise:  // connecté du coup utilise une autre couleur
                couleur_prise.add(couleur_utilise[voisin])
             
             
        

        couleur_initiale = 1 
        
        while couleur_initiale in couleur_prise:
            couleur_initiale = couleur_initiale + 1 # // chercher un autre couleur pour noeud 

        
        
        couleur_utilise[noeud] = couleur_initiale
    

    cliques = {} # // regrouper les cliques trouvés 
    
    for noeud, numéro in couleur_utilise.items():
        if numéro not in cliques:
            cliques[numéro] = []

        cliques[numéro].append(noeud) # // les cliques trouvés 
           
    return cliques


#------------------------------------------------------------------------------------------------

 

