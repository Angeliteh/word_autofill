"""
Pantalla de selección de plantilla para el sistema de certificaciones médicas.
"""
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget,
    QLabel, QPushButton, QRadioButton, QButtonGroup
)
from PyQt5.QtCore import Qt, pyqtSignal
from app_styles import *

class SelectorPlantilla(QMainWindow):
    """
    Ventana de selección de plantilla.
    """
    
    # Señal que se emite cuando se selecciona una plantilla
    plantilla_seleccionada = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.plantilla_actual = None
        self.init_ui()
    
    def init_ui(self):
        """Inicializa la interfaz de usuario."""
        self.setWindowTitle("Sistema de Certificaciones Médicas")
        self.setFixedSize(500, 300)
        self.setStyleSheet(f"background-color: {BACKGROUND_COLOR};")

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)

        # Título
        title = QLabel("🏥 Sistema de Certificaciones Médicas")
        title.setStyleSheet(f"""
            font-size: 18px;
            font-weight: bold;
            color: {PRIMARY_COLOR};
            margin-bottom: 10px;
        """)
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        # Subtítulo
        subtitle = QLabel("Selecciona el tipo de certificación:")
        subtitle.setStyleSheet(f"""
            font-size: 12px;
            color: {LIGHT_TEXT_COLOR};
            margin-bottom: 20px;
        """)
        subtitle.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(subtitle)

        # Selector simple
        self.create_simple_selector(main_layout)

        # Botones
        self.create_simple_buttons(main_layout)

        central_widget.setLayout(main_layout)

        # Centrar ventana
        self.center_window()
    


    def create_simple_selector(self, layout):
        """Crea un selector simple con radio buttons."""
        # Grupo de botones
        self.button_group = QButtonGroup()

        # Radio button para licencias médicas
        self.radio_licencias = QRadioButton("📋 Licencias Médicas")
        self.radio_licencias.setStyleSheet(f"""
            QRadioButton {{
                font-size: 14px;
                color: {TEXT_COLOR};
                spacing: 10px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
            }}
            QRadioButton::indicator:unchecked {{
                border: 2px solid {BORDER_COLOR};
                border-radius: 9px;
                background-color: white;
            }}
            QRadioButton::indicator:checked {{
                border: 2px solid {PRIMARY_COLOR};
                border-radius: 9px;
                background-color: {PRIMARY_COLOR};
            }}
        """)
        self.radio_licencias.toggled.connect(lambda checked: self.on_option_selected("licencias") if checked else None)
        self.button_group.addButton(self.radio_licencias)

        # Radio button para cuidados maternos
        self.radio_maternos = QRadioButton("🤱 Cuidados Maternos")
        self.radio_maternos.setStyleSheet(f"""
            QRadioButton {{
                font-size: 14px;
                color: {TEXT_COLOR};
                spacing: 10px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
            }}
            QRadioButton::indicator:unchecked {{
                border: 2px solid {BORDER_COLOR};
                border-radius: 9px;
                background-color: white;
            }}
            QRadioButton::indicator:checked {{
                border: 2px solid {PRIMARY_COLOR};
                border-radius: 9px;
                background-color: {PRIMARY_COLOR};
            }}
        """)
        self.radio_maternos.toggled.connect(lambda checked: self.on_option_selected("maternos") if checked else None)
        self.button_group.addButton(self.radio_maternos)

        # Añadir al layout
        layout.addWidget(self.radio_licencias)
        layout.addWidget(self.radio_maternos)

    def create_simple_buttons(self, layout):
        """Crea botones simples."""
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignCenter)

        # Botón continuar
        self.continue_btn = QPushButton("Continuar")
        self.continue_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {PRIMARY_COLOR};
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 12px;
                min-width: 100px;
            }}
            QPushButton:hover {{
                background-color: {SECONDARY_COLOR};
            }}
            QPushButton:disabled {{
                background-color: {BORDER_COLOR};
                color: {LIGHT_TEXT_COLOR};
            }}
        """)
        self.continue_btn.setEnabled(False)
        self.continue_btn.clicked.connect(self.on_continue_clicked)

        # Botón salir
        exit_btn = QPushButton("Salir")
        exit_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {ERROR_COLOR};
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 12px;
                min-width: 100px;
            }}
            QPushButton:hover {{
                background-color: #d32f2f;
            }}
        """)
        exit_btn.clicked.connect(self.close)

        button_layout.addWidget(exit_btn)
        button_layout.addSpacing(20)
        button_layout.addWidget(self.continue_btn)

        layout.addLayout(button_layout)


    
    def on_option_selected(self, value):
        """Maneja la selección de una opción."""
        self.plantilla_actual = value
        self.continue_btn.setEnabled(True)
    
    def on_continue_clicked(self):
        """Maneja el click en continuar."""
        if self.plantilla_actual:
            self.plantilla_seleccionada.emit(self.plantilla_actual)
            self.close()
    
    def center_window(self):
        """Centra la ventana en la pantalla."""
        screen = QApplication.desktop().screenGeometry()
        size = self.geometry()
        self.move(
            (screen.width() - size.width()) // 2,
            (screen.height() - size.height()) // 2
        )

def main():
    """Función principal para probar el selector."""
    app = QApplication(sys.argv)
    
    def on_plantilla_selected(plantilla):
        print(f"Plantilla seleccionada: {plantilla}")
    
    selector = SelectorPlantilla()
    selector.plantilla_seleccionada.connect(on_plantilla_selected)
    selector.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
