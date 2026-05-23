# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 5.15.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide2.QtCore import *
from PySide2.QtGui import *
from PySide2.QtWidgets import *


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(732, 608)
        self.actionAbrir = QAction(MainWindow)
        self.actionAbrir.setObjectName(u"actionAbrir")
        self.actionGuardar = QAction(MainWindow)
        self.actionGuardar.setObjectName(u"actionGuardar")
        self.actionPuntos_cercanos = QAction(MainWindow)
        self.actionPuntos_cercanos.setObjectName(u"actionPuntos_cercanos")
        self.actionPuntos = QAction(MainWindow)
        self.actionPuntos.setObjectName(u"actionPuntos")
        self.actionPor_id = QAction(MainWindow)
        self.actionPor_id.setObjectName(u"actionPor_id")
        self.actionPor_distancia = QAction(MainWindow)
        self.actionPor_distancia.setObjectName(u"actionPor_distancia")
        self.actionPor_velocidad = QAction(MainWindow)
        self.actionPor_velocidad.setObjectName(u"actionPor_velocidad")
        self.actionConvertir_a_grafo = QAction(MainWindow)
        self.actionConvertir_a_grafo.setObjectName(u"actionConvertir_a_grafo")
        self.actionRecuperar_part_culas = QAction(MainWindow)
        self.actionRecuperar_part_culas.setObjectName(u"actionRecuperar_part_culas")
        self.actionSimulated_annealing = QAction(MainWindow)
        self.actionSimulated_annealing.setObjectName(u"actionSimulated_annealing")
        self.actionMostrar_grafo = QAction(MainWindow)
        self.actionMostrar_grafo.setObjectName(u"actionMostrar_grafo")
        self.actionKruskal = QAction(MainWindow)
        self.actionKruskal.setObjectName(u"actionKruskal")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.gridLayout_3 = QGridLayout(self.tab)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.particle_groupBox = QGroupBox(self.tab)
        self.particle_groupBox.setObjectName(u"particle_groupBox")
        self.gridLayout = QGridLayout(self.particle_groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.mostrar_pushButton = QPushButton(self.particle_groupBox)
        self.mostrar_pushButton.setObjectName(u"mostrar_pushButton")

        self.gridLayout.addWidget(self.mostrar_pushButton, 6, 3, 1, 1)

        self.destiny_x_spinBox = QSpinBox(self.particle_groupBox)
        self.destiny_x_spinBox.setObjectName(u"destiny_x_spinBox")
        self.destiny_x_spinBox.setMaximumSize(QSize(16777215, 16777215))
        self.destiny_x_spinBox.setMaximum(500)

        self.gridLayout.addWidget(self.destiny_x_spinBox, 0, 1, 1, 2)

        self.label = QLabel(self.particle_groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.blue_spinBox = QSpinBox(self.particle_groupBox)
        self.blue_spinBox.setObjectName(u"blue_spinBox")
        self.blue_spinBox.setMaximum(255)

        self.gridLayout.addWidget(self.blue_spinBox, 5, 1, 1, 2)

        self.rate_lineEdit = QLineEdit(self.particle_groupBox)
        self.rate_lineEdit.setObjectName(u"rate_lineEdit")

        self.gridLayout.addWidget(self.rate_lineEdit, 2, 1, 1, 2)

        self.label_3 = QLabel(self.particle_groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.green_spinBox = QSpinBox(self.particle_groupBox)
        self.green_spinBox.setObjectName(u"green_spinBox")
        self.green_spinBox.setMaximum(255)

        self.gridLayout.addWidget(self.green_spinBox, 4, 1, 1, 2)

        self.label_5 = QLabel(self.particle_groupBox)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.destiny_y_spinBox = QSpinBox(self.particle_groupBox)
        self.destiny_y_spinBox.setObjectName(u"destiny_y_spinBox")
        self.destiny_y_spinBox.setMaximum(500)

        self.gridLayout.addWidget(self.destiny_y_spinBox, 1, 1, 1, 2)

        self.agregar_inicio_pushButton = QPushButton(self.particle_groupBox)
        self.agregar_inicio_pushButton.setObjectName(u"agregar_inicio_pushButton")

        self.gridLayout.addWidget(self.agregar_inicio_pushButton, 6, 0, 1, 2)

        self.label_2 = QLabel(self.particle_groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.agregar_final_pushButton = QPushButton(self.particle_groupBox)
        self.agregar_final_pushButton.setObjectName(u"agregar_final_pushButton")

        self.gridLayout.addWidget(self.agregar_final_pushButton, 6, 2, 1, 1)

        self.label_4 = QLabel(self.particle_groupBox)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.red_spinBox = QSpinBox(self.particle_groupBox)
        self.red_spinBox.setObjectName(u"red_spinBox")
        self.red_spinBox.setMaximum(255)

        self.gridLayout.addWidget(self.red_spinBox, 3, 1, 1, 2)

        self.label_6 = QLabel(self.particle_groupBox)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 5, 0, 1, 1)


        self.gridLayout_3.addWidget(self.particle_groupBox, 0, 0, 1, 1)

        self.plainTextEdit = QPlainTextEdit(self.tab)
        self.plainTextEdit.setObjectName(u"plainTextEdit")

        self.gridLayout_3.addWidget(self.plainTextEdit, 1, 0, 1, 1)

        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.gridLayout_4 = QGridLayout(self.tab_2)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.buscar_lineEdit = QLineEdit(self.tab_2)
        self.buscar_lineEdit.setObjectName(u"buscar_lineEdit")

        self.gridLayout_4.addWidget(self.buscar_lineEdit, 1, 0, 1, 1)

        self.buscar_pushButton = QPushButton(self.tab_2)
        self.buscar_pushButton.setObjectName(u"buscar_pushButton")

        self.gridLayout_4.addWidget(self.buscar_pushButton, 1, 1, 1, 1)

        self.mostrar_tabla_pushButton = QPushButton(self.tab_2)
        self.mostrar_tabla_pushButton.setObjectName(u"mostrar_tabla_pushButton")

        self.gridLayout_4.addWidget(self.mostrar_tabla_pushButton, 1, 2, 1, 1)

        self.tabla = QTableWidget(self.tab_2)
        self.tabla.setObjectName(u"tabla")

        self.gridLayout_4.addWidget(self.tabla, 0, 0, 1, 3)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.gridLayout_5 = QGridLayout(self.tab_3)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.limpiar_pushButton = QPushButton(self.tab_3)
        self.limpiar_pushButton.setObjectName(u"limpiar_pushButton")

        self.gridLayout_5.addWidget(self.limpiar_pushButton, 2, 1, 1, 1)

        self.dibujar_pushButton = QPushButton(self.tab_3)
        self.dibujar_pushButton.setObjectName(u"dibujar_pushButton")

        self.gridLayout_5.addWidget(self.dibujar_pushButton, 2, 0, 1, 1)

        self.horizontalSlider = QSlider(self.tab_3)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setMinimum(2)
        self.horizontalSlider.setMaximum(10000)
        self.horizontalSlider.setOrientation(Qt.Horizontal)

        self.gridLayout_5.addWidget(self.horizontalSlider, 4, 1, 1, 1)

        self.puntos_spinBox = QSpinBox(self.tab_3)
        self.puntos_spinBox.setObjectName(u"puntos_spinBox")
        self.puntos_spinBox.setMinimum(2)
        self.puntos_spinBox.setMaximum(10000)

        self.gridLayout_5.addWidget(self.puntos_spinBox, 4, 0, 1, 1)

        self.graphicsView = QGraphicsView(self.tab_3)
        self.graphicsView.setObjectName(u"graphicsView")

        self.gridLayout_5.addWidget(self.graphicsView, 1, 0, 1, 2)

        self.tabWidget.addTab(self.tab_3, "")

        self.gridLayout_2.addWidget(self.tabWidget, 2, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 732, 26))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        self.menuAlgortitmos = QMenu(self.menubar)
        self.menuAlgortitmos.setObjectName(u"menuAlgortitmos")
        self.menuVer = QMenu(self.menubar)
        self.menuVer.setObjectName(u"menuVer")
        self.menuGrafo = QMenu(self.menubar)
        self.menuGrafo.setObjectName(u"menuGrafo")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        QWidget.setTabOrder(self.destiny_x_spinBox, self.destiny_y_spinBox)
        QWidget.setTabOrder(self.destiny_y_spinBox, self.rate_lineEdit)
        QWidget.setTabOrder(self.rate_lineEdit, self.red_spinBox)
        QWidget.setTabOrder(self.red_spinBox, self.green_spinBox)
        QWidget.setTabOrder(self.green_spinBox, self.blue_spinBox)
        QWidget.setTabOrder(self.blue_spinBox, self.agregar_inicio_pushButton)
        QWidget.setTabOrder(self.agregar_inicio_pushButton, self.agregar_final_pushButton)
        QWidget.setTabOrder(self.agregar_final_pushButton, self.mostrar_pushButton)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menubar.addAction(self.menuVer.menuAction())
        self.menubar.addAction(self.menuAlgortitmos.menuAction())
        self.menubar.addAction(self.menuGrafo.menuAction())
        self.menuArchivo.addAction(self.actionAbrir)
        self.menuArchivo.addAction(self.actionGuardar)
        self.menuAlgortitmos.addAction(self.actionPuntos_cercanos)
        self.menuAlgortitmos.addSeparator()
        self.menuAlgortitmos.addAction(self.actionSimulated_annealing)
        self.menuAlgortitmos.addAction(self.actionKruskal)
        self.menuVer.addAction(self.actionPuntos)
        self.menuVer.addSeparator()
        self.menuVer.addAction(self.actionPor_id)
        self.menuVer.addAction(self.actionPor_distancia)
        self.menuVer.addAction(self.actionPor_velocidad)
        self.menuGrafo.addAction(self.actionConvertir_a_grafo)
        self.menuGrafo.addAction(self.actionMostrar_grafo)
        self.menuGrafo.addSeparator()

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAbrir.setText(QCoreApplication.translate("MainWindow", u"Abrir", None))
#if QT_CONFIG(shortcut)
        self.actionAbrir.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
#endif // QT_CONFIG(shortcut)
        self.actionGuardar.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
#if QT_CONFIG(shortcut)
        self.actionGuardar.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
#endif // QT_CONFIG(shortcut)
        self.actionPuntos_cercanos.setText(QCoreApplication.translate("MainWindow", u"Puntos cercanos", None))
        self.actionPuntos.setText(QCoreApplication.translate("MainWindow", u"Puntos", None))
        self.actionPor_id.setText(QCoreApplication.translate("MainWindow", u"Por id", None))
        self.actionPor_distancia.setText(QCoreApplication.translate("MainWindow", u"Por distancia", None))
        self.actionPor_velocidad.setText(QCoreApplication.translate("MainWindow", u"Por velocidad", None))
        self.actionConvertir_a_grafo.setText(QCoreApplication.translate("MainWindow", u"Convertir a grafo", None))
        self.actionRecuperar_part_culas.setText(QCoreApplication.translate("MainWindow", u"Recuperar part\u00edculas", None))
        self.actionSimulated_annealing.setText(QCoreApplication.translate("MainWindow", u"Simulated annealing", None))
        self.actionMostrar_grafo.setText(QCoreApplication.translate("MainWindow", u"Mostrar grafo", None))
        self.actionKruskal.setText(QCoreApplication.translate("MainWindow", u"Kruskal", None))
        self.particle_groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Particle", None))
        self.mostrar_pushButton.setText(QCoreApplication.translate("MainWindow", u"Mostrar", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Destiny x:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Rate:", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Green:", None))
        self.agregar_inicio_pushButton.setText(QCoreApplication.translate("MainWindow", u"Agregar inicio", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Destiny y:", None))
        self.agregar_final_pushButton.setText(QCoreApplication.translate("MainWindow", u"Agregar final", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Red:", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Blue:", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"Agregar", None))
        self.buscar_lineEdit.setInputMask("")
        self.buscar_lineEdit.setText("")
        self.buscar_lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Identificador de part\u00edcula", None))
        self.buscar_pushButton.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.mostrar_tabla_pushButton.setText(QCoreApplication.translate("MainWindow", u"Mostrar", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"Tabla", None))
        self.limpiar_pushButton.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.dibujar_pushButton.setText(QCoreApplication.translate("MainWindow", u"Dibujar", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"Gr\u00e1fico", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuAlgortitmos.setTitle(QCoreApplication.translate("MainWindow", u"Algortitmos", None))
        self.menuVer.setTitle(QCoreApplication.translate("MainWindow", u"Ver ", None))
        self.menuGrafo.setTitle(QCoreApplication.translate("MainWindow", u"Grafo", None))
    # retranslateUi

