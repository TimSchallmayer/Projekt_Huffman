from haeufigkeit import *
from binbaum import *

def codieren (data):
    huffman_baum = Binbaum() 
    liste_knoten = []
    for zeichen, haeufigkeit in data.items():
        liste_knoten.append(Knoten(zeichen, haeufigkeit))
    while(len(liste_knoten) != 1):
        pass
    
    huffman_baum = liste_knoten[0]   
    return huffman_baum
  
