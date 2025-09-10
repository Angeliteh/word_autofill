"""
Diálogos personalizados para la aplicación de licencias médicas.
"""
from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QScrollArea, QWidget, QFrame, QTextEdit, QGroupBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap, QPainter, QColor
from app_styles import *

class ResultadosExtraccionDialog(QDialog):
    """
    Diálogo personalizado para mostrar los resultados de la extracción de PDF.
    """
    
    def __init__(self, campos_extraidos, parent=None):
        super().__init__(parent)
        self.campos_extraidos = campos_extraidos
        self.resultado = False  # False = Cancelar, True = Aceptar
        self.init_ui()
    
    def init_ui(self):
        """Inicializa la interfaz del diálogo."""
        self.setWindowTitle("Resultados de la Extracción OCR")
        self.setFixedSize(650, 550)
        self.setStyleSheet(f"background-color: {BACKGROUND_COLOR};")

        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Título con icono
        self.create_header(main_layout)
        
        # Estadísticas
        self.create_stats_section(main_layout)
        
        # Área de resultados
        self.create_results_section(main_layout)
        
        # Botones
        self.create_buttons_section(main_layout)
        
        self.setLayout(main_layout)
    
    def create_header(self, layout):
        """Crea el encabezado del diálogo."""
        header_layout = QHBoxLayout()
        
        # Icono
        icon_label = QLabel("🔍")
        icon_label.setStyleSheet("font-size: 32px;")
        header_layout.addWidget(icon_label)
        
        # Título y subtítulo
        title_layout = QVBoxLayout()
        
        title = QLabel("Extracción Completada")
        title.setStyleSheet(f"""
            font-size: 18px;
            font-weight: bold;
            color: {PRIMARY_COLOR};
            margin: 0px;
        """)
        
        subtitle = QLabel("Revisa los datos extraídos del PDF")
        subtitle.setStyleSheet(f"""
            font-size: 12px;
            color: {LIGHT_TEXT_COLOR};
            margin: 0px;
        """)
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        title_layout.setSpacing(2)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
    
    def create_stats_section(self, layout):
        """Crea la sección de estadísticas compacta."""
        # Separar campos
        campos_encontrados = {k: v for k, v in self.campos_extraidos.items() if v.strip()}
        campos_faltantes = {k: v for k, v in self.campos_extraidos.items() if not v.strip()}

        # Crear una barra de estadísticas compacta
        stats_frame = QFrame()
        stats_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {CONTENT_BACKGROUND_COLOR};
                border: 1px solid {BORDER_COLOR};
                border-radius: 6px;
                padding: 8px;
                max-height: 50px;
            }}
        """)

        stats_layout = QHBoxLayout()
        stats_layout.setContentsMargins(10, 5, 10, 5)
        stats_layout.setSpacing(20)

        # Estadística compacta de extraídos
        extraidos_label = QLabel(f"✅ {len(campos_encontrados)} extraídos")
        extraidos_label.setStyleSheet(f"""
            color: {SUCCESS_COLOR};
            font-weight: bold;
            font-size: 12px;
        """)

        # Estadística compacta de faltantes
        faltantes_label = QLabel(f"❌ {len(campos_faltantes)} faltantes")
        faltantes_label.setStyleSheet(f"""
            color: {WARNING_COLOR};
            font-weight: bold;
            font-size: 12px;
        """)

        # Estadística compacta de total
        total_label = QLabel(f"📊 {len(self.campos_extraidos)} total")
        total_label.setStyleSheet(f"""
            color: {PRIMARY_COLOR};
            font-weight: bold;
            font-size: 12px;
        """)

        stats_layout.addWidget(extraidos_label)
        stats_layout.addWidget(faltantes_label)
        stats_layout.addWidget(total_label)
        stats_layout.addStretch()

        stats_frame.setLayout(stats_layout)
        layout.addWidget(stats_frame)
    

    
    def create_results_section(self, layout):
        """Crea la sección de resultados detallados."""
        # Separar campos
        campos_encontrados = {k: v for k, v in self.campos_extraidos.items() if v.strip()}
        campos_faltantes = {k: v for k, v in self.campos_extraidos.items() if not v.strip()}
        
        # Área de scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{
                border: 1px solid {BORDER_COLOR};
                border-radius: 8px;
                background-color: {CONTENT_BACKGROUND_COLOR};
            }}
        """)
        
        # Widget contenedor
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        
        # Campos extraídos
        if campos_encontrados:
            extraidos_group = QGroupBox("✅ Campos extraídos exitosamente")
            extraidos_group.setStyleSheet(f"""
                QGroupBox {{
                    font-weight: bold;
                    color: {SUCCESS_COLOR};
                    border: 1px solid {SUCCESS_COLOR};
                    border-radius: 5px;
                    margin-top: 5px;
                    padding-top: 8px;
                    font-size: 13px;
                }}
                QGroupBox::title {{
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px;
                }}
            """)

            extraidos_layout = QVBoxLayout()
            extraidos_layout.setSpacing(5)

            for campo, valor in campos_encontrados.items():
                item_layout = QHBoxLayout()
                item_layout.setContentsMargins(5, 2, 5, 2)

                campo_label = QLabel(f"• {campo}:")
                campo_label.setStyleSheet(f"""
                    font-weight: bold;
                    color: {TEXT_COLOR};
                    font-size: 11px;
                    min-width: 100px;
                    max-width: 100px;
                """)

                valor_label = QLabel(valor[:50] + "..." if len(valor) > 50 else valor)
                valor_label.setStyleSheet(f"""
                    color: {LIGHT_TEXT_COLOR};
                    font-size: 11px;
                """)
                valor_label.setWordWrap(True)

                item_layout.addWidget(campo_label)
                item_layout.addWidget(valor_label)
                item_layout.addStretch()

                extraidos_layout.addLayout(item_layout)

            extraidos_group.setLayout(extraidos_layout)
            scroll_layout.addWidget(extraidos_group)
        
        # Campos faltantes
        if campos_faltantes:
            faltantes_group = QGroupBox("❌ Campos que necesitan ser completados manualmente")
            faltantes_group.setStyleSheet(f"""
                QGroupBox {{
                    font-weight: bold;
                    color: {WARNING_COLOR};
                    border: 1px solid {WARNING_COLOR};
                    border-radius: 5px;
                    margin-top: 5px;
                    padding-top: 8px;
                    font-size: 13px;
                }}
                QGroupBox::title {{
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px;
                }}
            """)

            faltantes_layout = QVBoxLayout()
            faltantes_layout.setSpacing(3)

            # Organizar campos faltantes en filas de 3 para ahorrar espacio
            campos_lista = list(campos_faltantes.keys())
            for i in range(0, len(campos_lista), 3):
                row_layout = QHBoxLayout()
                row_layout.setContentsMargins(5, 2, 5, 2)

                for j in range(3):
                    if i + j < len(campos_lista):
                        campo = campos_lista[i + j]
                        campo_label = QLabel(f"• {campo}")
                        campo_label.setStyleSheet(f"""
                            color: {TEXT_COLOR};
                            font-size: 11px;
                        """)
                        row_layout.addWidget(campo_label)
                    else:
                        row_layout.addStretch()

                faltantes_layout.addLayout(row_layout)

            faltantes_group.setLayout(faltantes_layout)
            scroll_layout.addWidget(faltantes_group)
        
        scroll_widget.setLayout(scroll_layout)
        scroll_area.setWidget(scroll_widget)
        
        layout.addWidget(scroll_area)
    
    def create_buttons_section(self, layout):
        """Crea la sección de botones."""
        button_layout = QHBoxLayout()
        
        # Botón cancelar
        cancel_btn = QPushButton("❌ Cancelar")
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {ERROR_COLOR};
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: #d32f2f;
            }}
        """)
        cancel_btn.clicked.connect(self.reject)
        
        # Botón aceptar
        accept_btn = QPushButton("✅ Cargar Datos")
        accept_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {SUCCESS_COLOR};
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: #388e3c;
            }}
        """)
        accept_btn.clicked.connect(self.accept)
        
        button_layout.addStretch()
        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(accept_btn)
        
        layout.addLayout(button_layout)
