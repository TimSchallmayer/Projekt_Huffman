from binbaum import Knoten


def codieren(data):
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

        return liste_knoten[0] 
    return None
