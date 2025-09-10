"""
Estilos para la aplicación de Licencias Médicas
"""

# Colores principales
PRIMARY_COLOR = "#1976D2"  # Azul principal
SECONDARY_COLOR = "#03A9F4"  # Azul secundario
ACCENT_COLOR = "#FF5722"  # Naranja acento
BACKGROUND_COLOR = "#F5F5F5"  # Gris claro para fondo
CONTENT_BACKGROUND_COLOR = "#FFFFFF"  # Blanco para contenido
TEXT_COLOR = "#212121"  # Casi negro para texto
LIGHT_TEXT_COLOR = "#757575"  # Gris para texto secundario
SUCCESS_COLOR = "#4CAF50"  # Verde para éxito
WARNING_COLOR = "#FFB007"  # Amarillo para advertencias
ERROR_COLOR = "#F44336"  # Rojo para errores
BORDER_COLOR = "#BDBDBD"  # Gris para bordes
HOVER_COLOR = "#E3F2FD"  # Azul muy claro para hover

# Estilos para la ventana principal
MAIN_WINDOW_STYLE = f"""
    QMainWindow {{
        background-color: {BACKGROUND_COLOR};
    }}
    QStatusBar {{
        background-color: {PRIMARY_COLOR};
        color: white;
        font-weight: bold;
    }}
"""

# Estilos para etiquetas
TITLE_LABEL_STYLE = f"""
    font-size: 24px;
    font-weight: bold;
    color: {PRIMARY_COLOR};
    margin: 10px;
    padding: 5px;
"""

SUBTITLE_LABEL_STYLE = f"""
    font-size: 16px;
    color: {LIGHT_TEXT_COLOR};
    margin-bottom: 20px;
"""

# Estilos para grupos
GROUP_BOX_STYLE = f"""
    QGroupBox {{
        font-size: 14px;
        font-weight: bold;
        border: 1px solid {BORDER_COLOR};
        border-radius: 8px;
        margin-top: 15px;
        padding-top: 16px;
        background-color: {CONTENT_BACKGROUND_COLOR};
    }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 10px;
        padding: 0 5px;
        color: {PRIMARY_COLOR};
        background-color: {CONTENT_BACKGROUND_COLOR};
    }}
"""

# Estilos para campos de texto
LINE_EDIT_STYLE = f"""
    QLineEdit {{
        border: 1px solid {BORDER_COLOR};
        border-radius: 4px;
        padding: 8px;
        background-color: white;
        selection-background-color: {SECONDARY_COLOR};
        font-size: 13px;
    }}
    QLineEdit:focus {{
        border: 2px solid {PRIMARY_COLOR};
    }}
"""

# Estilos para botones
BUTTON_STYLE = f"""
    QPushButton {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border: none;
        border-radius: 4px;
        padding: 10px 20px;
        font-size: 14px;
        font-weight: bold;
    }}
    QPushButton:hover {{
        background-color: {SECONDARY_COLOR};
    }}
    QPushButton:pressed {{
        background-color: #0D47A1;
    }}
    QPushButton:disabled {{
        background-color: #BDBDBD;
        color: #757575;
    }}
"""

SECONDARY_BUTTON_STYLE = f"""
    QPushButton {{
        background-color: white;
        color: {PRIMARY_COLOR};
        border: 1px solid {PRIMARY_COLOR};
        border-radius: 4px;
        padding: 10px 20px;
        font-size: 14px;
    }}
    QPushButton:hover {{
        background-color: #E3F2FD;
    }}
    QPushButton:pressed {{
        background-color: #BBDEFB;
    }}
"""

# Estilos para campos específicos
DATE_FIELD_STYLE = f"""
    QDateEdit {{
        border: 1px solid {BORDER_COLOR};
        border-radius: 4px;
        padding: 8px;
        background-color: white;
        selection-background-color: {SECONDARY_COLOR};
    }}
    QDateEdit:focus {{
        border: 2px solid {PRIMARY_COLOR};
    }}
"""

COMBO_BOX_STYLE = f"""
    QComboBox {{
        border: 1px solid {BORDER_COLOR};
        border-radius: 4px;
        padding: 8px;
        background-color: white;
        selection-background-color: {SECONDARY_COLOR};
    }}
    QComboBox:focus {{
        border: 2px solid {PRIMARY_COLOR};
    }}
    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 20px;
        border-left-width: 1px;
        border-left-color: {BORDER_COLOR};
        border-left-style: solid;
    }}
"""

# Estilos para mensajes
SUCCESS_MESSAGE_STYLE = f"""
    background-color: {SUCCESS_COLOR};
    color: white;
    padding: 10px;
    border-radius: 4px;
    font-weight: bold;
"""

WARNING_MESSAGE_STYLE = f"""
    background-color: {WARNING_COLOR};
    color: white;
    padding: 10px;
    border-radius: 4px;
    font-weight: bold;
"""

ERROR_MESSAGE_STYLE = f"""
    background-color: {ERROR_COLOR};
    color: white;
    padding: 10px;
    border-radius: 4px;
    font-weight: bold;
"""

# Función para aplicar estilos a toda la aplicación
def apply_app_style(app):
    """Aplica estilos globales a toda la aplicación"""
    # Aplicar estilo Fusion (más moderno)
    app.setStyle("Fusion")

    # Aplicar hoja de estilos global
    app.setStyleSheet(f"""
        QMainWindow, QDialog, QWidget {{
            background-color: {BACKGROUND_COLOR};
        }}
        QLabel {{
            color: {TEXT_COLOR};
        }}
        QPushButton {{
            {BUTTON_STYLE}
        }}
        QLineEdit {{
            {LINE_EDIT_STYLE}
        }}
        QGroupBox {{
            {GROUP_BOX_STYLE}
        }}
        QStatusBar {{
            background-color: {PRIMARY_COLOR};
            color: white;
            font-weight: bold;
            padding: 5px;
        }}

        /* Estilo para contenedores con sombra */
        #shadowContainer {{
            border: none;
            border-radius: 10px;
            padding: 2px;
        }}

        #shadowContainer QGroupBox {{
            margin-top: 10px;
            border: 1px solid {BORDER_COLOR};
            border-radius: 8px;
        }}

        /* Estilo para el scrollbar */
        QScrollBar:vertical {{
            background-color: #E0E0E0;
            width: 14px;
            margin: 0px;
            border-radius: 7px;
        }}

        QScrollBar::handle:vertical {{
            background-color: {SECONDARY_COLOR};
            min-height: 30px;
            border-radius: 7px;
        }}

        QScrollBar::handle:vertical:hover {{
            background-color: {PRIMARY_COLOR};
        }}

        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}

        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background-color: #E0E0E0;
            border-radius: 7px;
        }}

        /* Estilo para el scrollbar horizontal */
        QScrollBar:horizontal {{
            background-color: #E0E0E0;
            height: 14px;
            margin: 0px;
            border-radius: 7px;
        }}

        QScrollBar::handle:horizontal {{
            background-color: {SECONDARY_COLOR};
            min-width: 30px;
            border-radius: 7px;
        }}

        QScrollBar::handle:horizontal:hover {{
            background-color: {PRIMARY_COLOR};
        }}

        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
            width: 0px;
        }}

        QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
            background-color: #E0E0E0;
            border-radius: 7px;
        }}

        /* Estilo para el área de scroll */
        QScrollArea {{
            border: none;
            background-color: {BACKGROUND_COLOR};
        }}
    """)
