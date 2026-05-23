from math import sqrt

def get_puntos(n: int, cont) -> list:
    puntos = []
    for i in cont:
        punto = (i.destino_x, i.destino_y, i.red, i.green, i.blue)
        puntos.append(punto)
    return puntos

def distancia_euclideana(x1, y1, x2, y2) -> float:
    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def puntos_mas_cercanos(cont) -> list:
    resultado = []
    for puntos_i in cont:
        x1 = puntos_i.destino_x
        y1 = puntos_i.destino_y
        min_dist = float('inf')
        cercano = (0, 0)
        for puntos_j in cont:
            if puntos_i != puntos_j:
                x2 = puntos_j.destino_x
                y2 = puntos_j.destino_y
                d = distancia_euclideana(x1, y1, x2, y2)
                if d < min_dist:
                    min_dist = d
                    cercano = (x2, y2)
        resultado.append(((x1, y1), cercano))
    return resultado

