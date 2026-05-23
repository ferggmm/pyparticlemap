from PySide2.QtWidgets import QMainWindow, QFileDialog, QMessageBox, QTableWidgetItem, QGraphicsScene
from PySide2.QtCore import Slot
from PySide2.QtGui import QPen, QColor, QTransform, QWheelEvent, QPainter, QAccessibleValueChangeEvent
from ui_mainwindow import Ui_MainWindow
from container import Container 
from particle import Particle 
from algoritmos import distancia_euclideana, get_puntos, puntos_mas_cercanos
from simulated_annealing import Simulator

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        self.container = Container()


        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.agregar_inicio_pushButton.clicked.connect(lambda: (self.click_agregar(True)))
        self.ui.agregar_final_pushButton.clicked.connect(lambda: (self.click_agregar(False)))
        self.ui.mostrar_pushButton.clicked.connect(self.click_mostrar)
        self.ui.mostrar_tabla_pushButton.clicked.connect(self.mostrar_Tabla)
        self.ui.buscar_pushButton.clicked.connect(self.buscar_id)
        

        self.ui.actionAbrir.triggered.connect(self.action_Abrir_Archivo)
        self.ui.actionGuardar.triggered.connect(self.action_Guardar_Archivo)
        self.ui.actionPuntos.triggered.connect(self.dibujar_puntos)##generar numeros P !!!
        self.ui.actionPuntos_cercanos.triggered.connect(self.mostrar_puntos_cercanos)
        self.ui.actionPor_id.triggered.connect(lambda: (self.ordenar(1)))
        self.ui.actionPor_distancia.triggered.connect(lambda: (self.ordenar(2)))
        self.ui.actionPor_velocidad.triggered.connect(lambda: (self.ordenar(3)))
        self.ui.actionConvertir_a_grafo.triggered.connect(self.convertir_grafo)
        self.ui.actionMostrar_grafo.triggered.connect(self.mostrar_grafo)
        self.ui.actionSimulated_annealing.triggered.connect(self.camino_annealing)
        self.ui.actionKruskal.triggered.connect(self.imprimir_kruskal)

    ##QSCENE
        self.ui.dibujar_pushButton.clicked.connect(self.dibujar_puntos)
        self.ui.limpiar_pushButton.clicked.connect(self.limpiar)
        self.scene = QGraphicsScene()
        self.ui.graphicsView.setScene(self.scene)
        self.ui.graphicsView.setRenderHint(QPainter.Antialiasing)
        self.ui.puntos_spinBox.valueChanged[int].connect(self.puntos_spinBox)
        self.ui.horizontalSlider.valueChanged[int].connect(self.horizontalSlider)
        

    def wheelEvent(self, event: QWheelEvent) -> None:
        #print(event.delta())
        if event.delta() > 0:
            self.ui.graphicsView.scale(1.2, 1.2)
        else:
            self.ui.graphicsView.scale(0.8, 0.8)

    @Slot()
    def dibujar_puntos(self):
        self.limpiar()
        pen = QPen()
        pen.setWidth(2)
        self.puntos = get_puntos(self.ui.puntos_spinBox.value(), self.container)
        #print(self.puntos)

        for punto in self.puntos:
            x = punto[0]
            y = punto[1]

            color = QColor(punto[2], punto[3], punto[4])
            pen.setColor(color)
            
            self.scene.addEllipse(x - 3, y - 3, 6, 6, pen)
        

    @Slot()
    def ordenar(self, by: int):
        if by == 1:
            self.container.spot.sort(key=lambda particula: particula.id)
        elif by == 2:
            self.container.spot.sort(key=lambda particula: particula.distancia, reverse=True)
        elif by == 3:
            self.container.spot.sort(key=lambda particula: particula.velocidad)
        
        
    @Slot()
    def puntos_spinBox(self, x):
        self.ui.horizontalSlider.setValue(x) 

    @Slot()
    def horizontalSlider(self, x):
        self.ui.puntos_spinBox.setValue(x)
        #self.puntos = get_puntos(self.ui.puntos_spinBox.value())   
        
    @Slot()
    def limpiar(self) -> None:
        #print("limpio")
        self.scene.clear()

    @Slot()
    def mostrar_puntos_cercanos(self):
        resultado = puntos_mas_cercanos(self.container.spot)
        print(resultado)
        #pprint(resultado)
        pen = QPen()
        pen.setWidth(2)
        for punto1, punto2 in resultado:
            x1 = punto1[0]
            y1 = punto1[1]
            x2 = punto2[0]
            y2 = punto2[1]
            self.scene.addLine(x1, y1, x2, y2, pen)

    ##FIN_QSCENE

    @Slot()
    def click_agregar(self, where: bool) -> None:
        destino_x = self.ui.destiny_x_spinBox.value()
        destino_y = self.ui.destiny_y_spinBox.value()
        velocidad = self.ui.rate_lineEdit.text()
        rojo = self.ui.red_spinBox.value()
        verde = self.ui.green_spinBox.value()
        azul = self.ui.blue_spinBox.value()

        myParticle = Particle(
                        Particle.counter, 0,
                        0, destino_x,
                        destino_y, velocidad,
                        rojo, verde,
                        azul
        )
        if where:
            self.container.agregar_inicio(myParticle)
        else:
            self.container.agregar_final(myParticle)

    @Slot()
    def click_mostrar(self) -> None:
        self.ui.plainTextEdit.clear()
        self.ui.plainTextEdit.insertPlainText(str(self.container))

    @Slot()
    def action_Abrir_Archivo(self):
        ubicacion = QFileDialog.getOpenFileName(self, 'Abrir Archivo', '.', 'JSON (*.json)')[0]
        if self.container.abrir(ubicacion):
            QMessageBox.information(self, "Exito", "Se abrio el archivo " + ubicacion)
        else:
            QMessageBox.information(self, "Error", "No se pudo abrir el archivo " + ubicacion)
        

    @Slot()
    def action_Guardar_Archivo(self):
        ubicacion = QFileDialog.getSaveFileName(self, 'Guardar Archivo', '.', 'JSON (*.json)')[0]
        if self.container.guardar(ubicacion):
            QMessageBox.information(self, "Exito", "Se pudo crear el archivo " + ubicacion)
        else:
            QMessageBox.information(self, "Error", "No se pudo crear el archivo " + ubicacion)

    @Slot()
    def mostrar_Tabla(self):
        self.ui.tabla.setColumnCount(8)
        headers = ["ID", "Destino x", "Destino y", "Velocidad", "Red", "Green", "Blue", "Distancia"]
        self.ui.tabla.setHorizontalHeaderLabels(headers)

        self.ui.tabla.setRowCount(len(self.container))

        row = 0
        for part in self.container:
            id_widget = QTableWidgetItem(str(part.id))
            destino_x_widget = QTableWidgetItem(str(part.destino_x))
            destino_y__widget = QTableWidgetItem(str(part.destino_y))
            velocidad_widget = QTableWidgetItem(str(part.velocidad))
            rojo_widget = QTableWidgetItem(str(part.red))
            verde_widget = QTableWidgetItem(str(part.green))
            azul_widget = QTableWidgetItem(str(part.blue))
            distancia_widget = QTableWidgetItem(str(part.distancia))


            self.ui.tabla.setItem(row, 0, id_widget)
            self.ui.tabla.setItem(row, 1, destino_x_widget)
            self.ui.tabla.setItem(row, 2, destino_y__widget)
            self.ui.tabla.setItem(row, 3, velocidad_widget)
            self.ui.tabla.setItem(row, 4, rojo_widget)
            self.ui.tabla.setItem(row, 5, verde_widget)
            self.ui.tabla.setItem(row, 6, azul_widget)
            self.ui.tabla.setItem(row, 7, distancia_widget)

            row += 1

    @Slot()
    def buscar_id(self):
        id = self.ui.buscar_lineEdit.text()

        encontrado = True

        for part in self.container:
            if id == str(part.id):
                print("ENCONTRE")
                self.ui.tabla.clear()
                self.ui.tabla.setRowCount(1)
                headers = ["ID", "Destino x", "Destino y", "Velocidad", "Red", "Green", "Blue", "Distancia"]
                self.ui.tabla.setHorizontalHeaderLabels(headers)

                id_widget = QTableWidgetItem(str(part.id))
                destino_x_widget = QTableWidgetItem(str(part.destino_x))
                destino_y__widget = QTableWidgetItem(str(part.destino_y))
                velocidad_widget = QTableWidgetItem(str(part.velocidad))
                rojo_widget = QTableWidgetItem(str(part.red))
                verde_widget = QTableWidgetItem(str(part.green))
                azul_widget = QTableWidgetItem(str(part.blue))
                distancia_widget = QTableWidgetItem(str(part.distancia))

                self.ui.tabla.setItem(0, 0, id_widget)
                self.ui.tabla.setItem(0, 1, destino_x_widget)
                self.ui.tabla.setItem(0, 2, destino_y__widget)
                self.ui.tabla.setItem(0, 3, velocidad_widget)
                self.ui.tabla.setItem(0, 4, rojo_widget)
                self.ui.tabla.setItem(0, 5, verde_widget)
                self.ui.tabla.setItem(0, 6, azul_widget)
                self.ui.tabla.setItem(0, 7, distancia_widget)

                encontrado = True
                return
        if encontrado:
            QMessageBox.warning(
                self, 
                "Atencion",
                f'La particula con el identificador "{id}" no fue encontrado'
            )
    
    def convertir_grafo(self):
        adyacencia = self.container.generar_grafo()
        info_adyacencia = str(adyacencia)
        self.ui.plainTextEdit.setPlainText(info_adyacencia)
    
    def mostrar_grafo(self):
        graph = self.container.graph
        self.dibujar_grafo(graph)

    def dibujar_grafo(self, graph):
        pen = QPen()
        pen.setWidth(2)

        self.dibujar_puntos()

        for nodo, adyacentes in graph.items():
            for adyacente in adyacentes:
                self.scene.addLine(nodo[0] + 3, nodo[1] + 3, adyacente[0] + 3, adyacente[1] + 3, pen)

    @Slot()
    def camino_annealing(self):
        try:
            simulator = Simulator(self.container.graph, self.container.matriz_adyacencia)
        except ValueError as e:
            QMessageBox.warning(self, 'Simulated Annealing', str(e))
            return
        pen = QPen()
        camino = simulator.run()
        for i in range(len(camino) - 1):
            try:
                first = self.container.coordenadas[str(camino[i])]
                second = self.container.coordenadas[str(camino[i + 1])]
                self.scene.addLine(first[0] + 3, first[1] + 3, second[0] + 3, second[1] + 3, pen)
            except Exception:
                pass
            pen.setColor(QColor(252, 192, 228))
    
    @Slot()
    def imprimir_kruskal(self):
        aristas = self.kruskal()
        pen = QPen()
        pen.setWidth(2)
        for arista in aristas:
            self.scene.addLine(arista[0][0] + 3, arista[0][1] + 3, arista[1][0] + 3, arista[1][1] + 3, pen)
            pen.setColor(QColor(252, 192, 228))

    @Slot()
    def kruskal(self):
        aristas = []
        for nodo, adyacencias in self.container.matriz_adyacencia.items():
            for unica, distancia in adyacencias.items():
                aristas.append((nodo, unica, distancia))

        aristas.sort(key=lambda edge: edge[2])

        padre = {nodo: nodo for nodo in self.container.graph}

        def find(n):
            while padre[n] != n:
                padre[n] = padre[padre[n]]
                n = padre[n]
            return n

        def union(a, b):
            padre[find(a)] = find(b)

        minima_expansion = []
        for nodo1, nodo2, distancia in aristas:
            if find(nodo1) != find(nodo2):
                minima_expansion.append((nodo1, nodo2, distancia))
                union(nodo1, nodo2)

        return minima_expansion
