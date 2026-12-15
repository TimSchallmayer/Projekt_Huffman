from binbaum import *


def erstelle_baum(data):
    huffman_baum = Binbaum()
    liste_knoten = []
    for zeichen, frequenz in data.items():
        liste_knoten.append(Knoten(zeichen, frequenz))
    liste_knoten.sort(key=lambda knoten: knoten.haufigkeit)

    while len(liste_knoten) > 1:
        links = liste_knoten.pop(0)
        rechts = liste_knoten.pop(0)
        elternknoten = Knoten(
            links.inhalt + rechts.inhalt,
            links.haufigkeit + rechts.haufigkeit,
        )
        if links.tiefe_knoten() >= rechts.tiefe_knoten():
            elternknoten.rechts = links
            elternknoten.links = rechts
        else: 
            elternknoten.links = links
            elternknoten.rechts = rechts    
        liste_knoten.append(elternknoten)
        liste_knoten.sort(key=lambda knoten: knoten.haufigkeit)

    if liste_knoten:
        huffman_baum.baum = liste_knoten[0]
        return huffman_baum
    return None
def dekodiere(input, baum):
    nachricht = ""
    while len(input) != 0:
        zeichen, input1 = dekode_hilfe(input, baum.baum)
        nachricht += zeichen
        input = input1
    return nachricht   

def dekode_hilfe(input, K):
    if K == None:
        return 2
    if K.ist_blatt():
        return K.inhalt, input
    if input[0] == '0':
        return dekode_hilfe(input[1:], K.links)
    else:
        return dekode_hilfe(input[1:], K.rechts)
    

def zeichencode(baum, zeichen):
    code = ""
    akt = baum
    while not akt.ist_blatt():
        if zeichen in akt.links.inhalt:
            code += '0'
            akt = akt.links
        elif zeichen in akt.rechts.inhalt:
            code += '1'
            akt = akt.rechts
        else:
            return ""
    if zeichen == akt.inhalt:
        return code
    return ""
def baum_bauen(baumkey):
    baum = Binbaum()
    baum.baum = Knoten("", 0)
    akt = baum.baum
    akt_ebene = 0
    ebene = 0
    for i in baumkey:
        if i.isdigit():
            ebene = int(i)
            continue
        while ebene != akt_ebene:
            if akt.links == None:
                akt.links = Knoten("", 0)
                akt.links.oben = akt
                akt = akt.links
                akt_ebene +=1
            elif akt.rechts == None:
                akt.rechts = Knoten("", 0)
                akt.rechts.oben = akt
                akt = akt.rechts
                akt_ebene +=1
            else:
                akt = akt.oben
                akt_ebene -= 1
        akt.inhalt = i
        akt = akt.oben
        akt_ebene -= 1
    return baum.baum
        
    