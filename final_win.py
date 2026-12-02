# final_win.py
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt
import inst

class FinalWin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        self.show()

    def set_appear(self):
        self.setWindowTitle("Resultados")
        self.resize(inst.win_width, inst.win_height)
        self.move(inst.win_x, inst.win_y)

    def initUI(self):
        # ---------------------------------------------------------
        # PRÓXIMA CLASE: Aquí irá la lógica para calcular el índice
        # usando la fórmula de Ruffier y la edad del usuario.
        # ---------------------------------------------------------
        pass 
        
        # Por ahora, mostramos los textos por defecto que aparecen en el PDF
        self.lbl_index = QLabel(f"{inst.txt_index} 0")
        self.lbl_result = QLabel(f"{inst.txt_workheart} no hay datos para esta edad")
        
        # Estilos para que se vean bien
        self.lbl_index.setStyleSheet("font-size: 20px;")
        self.lbl_result.setStyleSheet("font-size: 20px;")

        # Layout
        layout = QVBoxLayout()
        layout.addStretch(1) # Empuja el texto hacia el centro
        layout.addWidget(self.lbl_index, alignment=Qt.AlignCenter)
        layout.addStretch(1)
        layout.addWidget(self.lbl_result, alignment=Qt.AlignCenter)
        layout.addStretch(1)
        
        self.setLayout(layout)