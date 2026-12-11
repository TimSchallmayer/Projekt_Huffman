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
        elternknoten.links = links
        elternknoten.rechts = rechts
        liste_knoten.append(elternknoten)
        liste_knoten.sort(key=lambda knoten: knoten.haufigkeit)

    if liste_knoten:
        huffman_baum.baum = liste_knoten[0]
        return huffman_baum
    return None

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
    baumliste = ""
    for i in baumkey:
        if i.isalpha():
            baumliste.join(i)
    baumliste[::-1]