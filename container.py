from particle import Particle
import json

from graph import Graph

from algoritmos import distancia_euclideana as dist

class Container():
    def __init__(self) -> None:
        self.__spot = [ ]
        self.__graph = Graph()

    def __str__(self) -> str:
        return "".join(str(part) + "\n" for part in self.__spot)
    
    def __len__(self):
        return len(self.__spot)
    
    def __iter__(self):
        self.cont = 0
        
        return self
    
    def __next__(self):
        if self.cont < len(self.__spot):
            part = self.__spot[self.cont]
            self.cont += 1
            return part
        
        else: 
            raise StopIteration

    def agregar_inicio(self, part: Particle) -> None: 
        self.__spot.insert(0, part)
    
    def agregar_final(self, part: Particle) -> None:
        self.__spot.append(part)

    def mostrar(self) -> None:
        for part in self.__spot:
            print(part)

    def guardar(self, ubicacion):
        try:
            with open(ubicacion, 'w') as archivo:
                lista = [part.to_dict() for part in self.__spot]
                json.dump(lista, archivo, indent=5)
                return 1
        except Exception:
            return 0
    
    def abrir(self, ubicacion):
        try:
            with open(ubicacion, 'r') as archivo:
                lista = json.load(archivo)
                Particle.counter = 0
                self.__spot = [Particle(**part) for part in lista]
                return 1
        except Exception:
            return 0

    def generar_grafo(self):
        return self.__graph.create_graph(self.__spot)
        

    @property
    def graph(self):
        return self.__graph.graph
        
    @property
    def spot(self):
        return self.__spot

    @property
    def matriz_adyacencia(self):
        return self.__graph.matriz_adyacencia
    @property
    def coordenadas(self):
        return self.__graph.coordenadas