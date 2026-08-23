def livres_disponibles(livres):

    for livre in livres:
        if livre.disponible:
            yield livre