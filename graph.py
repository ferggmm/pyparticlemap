from algoritmos import distancia_euclideana as dist
class Graph:
    def __init__(self) -> None:
        self.__graph = { }
        self.__matriz_adyacencia = {} 

    def create_graph(self, spot: list):
        for part in spot:
            node = (part.destino_x, part.destino_y)
            adyacencia = (part.origen_x, part.origen_y)
            if node not in self.__graph:
                self.__graph[node] = [adyacencia]
            else:
                self.__graph[node].append(adyacencia)

        self.inversas()

        self.matriz()

        return self.__graph
    
    def inversas(self):
        for node, adyacencias in list(self.__graph.items()):
            for adyacencia in adyacencias:
                if adyacencia not in self.__graph:
                    self.__graph[adyacencia] = [node]
                else:
                    if node not in self.__graph[adyacencia]:
                        self.__graph[adyacencia].append(node)

    def matriz(self):
        self.__coordenadas = {str(nodo): (nodo[0], nodo[1]) for nodo, coord in self.__graph.items()}
        for nodo, adyacencias in self.__graph.items():
            self.__matriz_adyacencia[nodo] = {}
            for unica in adyacencias:
                if nodo != unica:
                    distancia = dist(nodo[0], nodo[1], unica[0], unica[1])
                    self.__matriz_adyacencia[nodo][unica] = distancia

    @property
    def graph(self):
        return self.__graph
    
    @property
    def coordenadas(self):
        return self.__coordenadas

    @property
    def matriz_adyacencia(self):
        return self.__matriz_adyacencia   