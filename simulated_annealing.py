from random import uniform, sample
from math import floor, e

from graph import Graph

class Simulator:
    def __init__(self, grafo, matriz, iteraciones: int = 10, temp_final: float = 0.001, enfriamiento: float = 0.83):
        self.__grafo = grafo
        self.__matriz = matriz
        self.__ciudades = list(self.__grafo.keys())
        self.__iteraciones = iteraciones
        self.__temp_final = temp_final
        self.__enfriamiento = enfriamiento

        if len(self.__ciudades) < 2:
            raise ValueError("Se necesitan al menos 2 nodos distintos para el Simulated Annealing.")

        self.__solucion_actual = self.generar_solucion()
        self.__temperatura = float(self.costo(self.__solucion_actual)) * 0.4
        if self.__temperatura == 0:
            self.__temperatura = 1.0

    def run(self):
        while self.__temperatura >= self.__temp_final:
            for _ in range(self.__iteraciones):
                solucion_candidata = self.gen_vecino_rand(self.__solucion_actual)
                delta = self.costo(solucion_candidata) - self.costo(self.__solucion_actual)
                probabilidad = -(delta / self.__temperatura)
                if delta < 0 or uniform(0, 1) < e ** probabilidad:
                    self.__solucion_actual = solucion_candidata
            self.__temperatura *= self.__enfriamiento
        return self.__solucion_actual

    def gen_vecino_rand(self, actual):
        num = int(floor(uniform(1, len(actual) - 1)))
        num2 = int(floor(uniform(1, len(actual) - 1)))
        solucion_candidata = actual[:]
        solucion_candidata[num], solucion_candidata[num2] = solucion_candidata[num2], solucion_candidata[num]
        return solucion_candidata

    def generar_solucion(self):
        self.__solucion_actual = sample(self.__ciudades, len(self.__ciudades))
        self.__solucion_actual.append(self.__solucion_actual[0])
        return self.__solucion_actual

    def costo(self, solucion) -> float:
        costo_total = 0
        for i in range(len(solucion) - 1):
            ciudad_actual = solucion[i]
            ciudad_siguiente = solucion[i + 1]
            try:
                costo_total += self.__matriz[ciudad_actual][ciudad_siguiente]
            except Exception:
                pass
        return costo_total

    @property
    def __len__(self):
        return len(self.__solucion_actual)
