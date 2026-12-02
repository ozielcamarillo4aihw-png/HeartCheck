# second_win.py
from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt
import inst
from final_win import FinalWin 

class TestWin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        self.connect()
        self.show()

    def set_appear(self):
        self.setWindowTitle("Prueba de Ruffier")
        self.resize(inst.win_width, inst.win_height)
        self.move(inst.win_x, inst.win_y)

    def initUI(self):
        # --- Elementos de entrada ---
        self.lbl_name = QLabel(inst.txt_name)
        self.input_name = QLineEdit()
        self.input_name.setFixedWidth(300) # <--- ANCHO FIJO PARA EL NOMBRE

        self.lbl_years = QLabel(inst.txt_years)
        self.input_years = QLineEdit()
        self.input_years.setFixedWidth(100) # <--- ANCHO FIJO PARA LOS AÑOS

        # --- Prueba 1 ---
        self.lbl_test1 = QLabel(inst.txt_test1)
        self.lbl_test1.setWordWrap(True)
        self.btn_test1 = QPushButton(inst.btn_start_test1)
        self.input_p1 = QLineEdit()
        self.input_p1.setFixedWidth(100) # <--- ANCHO FIJO PARA PULSO 1

        # --- Prueba 2 ---
        self.lbl_test2 = QLabel(inst.txt_test2)
        self.lbl_test2.setWordWrap(True)
        self.btn_test2 = QPushButton(inst.btn_start_test2)

        # --- Prueba 3 ---
        self.lbl_test3 = QLabel(inst.txt_test3)
        self.lbl_test3.setWordWrap(True)
        self.btn_test3 = QPushButton(inst.btn_start_test3)
        
        self.input_p2 = QLineEdit()
        self.input_p2.setFixedWidth(100) # <--- ANCHO FIJO PARA PULSO 2
        
        self.input_p3 = QLineEdit()
        self.input_p3.setFixedWidth(100) # <--- ANCHO FIJO PARA PULSO 3

        # --- Temporizador visual (Estático por ahora) ---
        self.lbl_timer = QLabel("00:00:00")
        self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold;")

        # --- Botón final ---
        self.btn_send = QPushButton(inst.txt_sendresults)

        # --- Layout (Organización) ---
        layout = QVBoxLayout()
        # IMPORTANTE: Usamos Qt.AlignLeft para que las cajas no se centren ni se estiren
        layout.addWidget(self.lbl_name)
        layout.addWidget(self.input_name, alignment=Qt.AlignLeft) 
        
        layout.addWidget(self.lbl_years)
        layout.addWidget(self.input_years, alignment=Qt.AlignLeft)
        
        layout.addWidget(self.lbl_test1)
        layout.addWidget(self.btn_test1, alignment=Qt.AlignLeft)
        layout.addWidget(self.input_p1, alignment=Qt.AlignLeft)
        
        layout.addWidget(self.lbl_test2)
        layout.addWidget(self.btn_test2, alignment=Qt.AlignLeft)

        layout.addWidget(self.lbl_test3)
        layout.addWidget(self.btn_test3, alignment=Qt.AlignLeft)
        
        # Ponemos P2 y P3 en horizontal y alineados a la izquierda
        h_layout = QHBoxLayout()
        h_layout.addWidget(self.input_p2)
        h_layout.addWidget(self.input_p3)
        h_layout.addStretch() # Esto empuja las cajas hacia la izquierda
        
        # Añadimos el layout horizontal al vertical principal
        layout.addLayout(h_layout)
        
        # Contenedor para separar la columna izquierda del reloj derecho
        h_timer_layout = QHBoxLayout()
        h_timer_layout.addLayout(layout) # La columna izquierda
        h_timer_layout.addWidget(self.lbl_timer, alignment=Qt.AlignRight | Qt.AlignTop) # El reloj a la derecha
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(h_timer_layout)
        main_layout.addWidget(self.btn_send, alignment=Qt.AlignCenter)
        
        self.setLayout(main_layout)

    def connect(self):
        # Funciones vacías por ahora
        self.btn_test1.clicked.connect(self.dummy_function)
        self.btn_test2.clicked.connect(self.dummy_function)
        self.btn_test3.clicked.connect(self.dummy_function)
        
        # El botón de enviar abre la pantalla 3
        self.btn_send.clicked.connect(self.send_results)

    def dummy_function(self):
        pass

    def send_results(self):
        self.hide()
        self.fw = FinalWin() 