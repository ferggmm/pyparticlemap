from algoritmos import distancia_euclideana as dist

class Particle:
    counter = 0
    def __init__(
            self, id: int = 0, origen_x: int = 0,
            origen_y: int = 0, destino_x: int = 0,
            destino_y: int = 0, velocidad: int = 0,
            red: int = 0, green: int = 0,
            blue: int = 0, distancia: float = -1.0
    ) -> None: 
        self.__id = id
        self.__origen_x = origen_x
        self.__origen_y = origen_y
        self.__destino_x = destino_x
        self.__destino_y = destino_y
        self.__velocidad = velocidad
        self.__red = red
        self.__green = green
        self.__blue = blue
        self.__distancia = dist(self.__origen_x, self.__origen_y, self.__destino_x, self.__destino_y) #if distancia == -1.0 else distancia
        type(self).counter += 1


    def __str__(self) -> str:
        return(
            "Identificador: " + str(self.__id) + "\n" +
            "Origen X: " + str(self.__origen_x) + "\t" +
            "Origen Y: " + str(self.__origen_y) + "\n" +
            "Destino X: " + str(self.__destino_x) + "\t" +
            "Destino Y: " + str(self.__destino_y) + "\n" +
            "Velocidad: " + str(self.__velocidad) + "\n" +
            "Rojo: " + str(self.__red) + "\n" +
            "Verde: " + str(self.__green) + "\n" +
            "Azul: " + str(self.__blue) + "\n" +
            "Distancia: " + str(self.__distancia) + "\n"
        )

    def to_dict(self):
        return{
            "id": self.__id,
            "origen_x": self.__origen_x,
            "origen_y": self.__origen_y,
            "destino_x": self.__destino_x,
            "destino_y": self.__destino_y,
            "red": self.__red,
            "green": self.__green,
            "blue": self.__blue,
            "velocidad": self.__velocidad
            #"distancia": self.__distancia,
        }
    
    @property
    def id(self):
        return self.__id
    
    @property
    def origen_x(self):
        return self.__origen_x
    
    @property
    def origen_y(self):
        return self.__origen_y
    
    @property
    def destino_x(self):
        return self.__destino_x
    
    @property
    def destino_y(self):
        return self.__destino_y
    
    @property
    def velocidad(self):
        return self.__velocidad
    
    @property
    def red(self):
        return self.__red
    
    @property
    def green(self):
        return self.__green
    
    @property
    def blue(self):
        return self.__blue
    
    @property
    def distancia(self):
        return self.__distancia
    
    


