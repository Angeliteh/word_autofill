import sys
import os
import re
from docx import Document
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QWidget, QMessageBox, QScrollArea,
    QGroupBox, QFormLayout, QFileDialog, QStatusBar, QFrame,
    QComboBox, QDateEdit, QSpinBox, QToolButton, QGraphicsDropShadowEffect,
    QDialog
)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont, QIcon, QColor
from app_styles import *  # Importar estilos
from simple_document_processor import SimpleDocumentProcessor  # Importar el procesador de documentos mejorado
from pdf_field_extractor import PDFFieldExtractor  # Importar el extractor de PDF
from custom_dialogs import ResultadosExtraccionDialog  # Importar diálogos personalizados

class DocumentProcessor:
    """Clase para procesar documentos Word y reemplazar campos."""

    @staticmethod
    def find_template_fields(doc_path):
        """
        Examina un documento Word y encuentra todos los campos de plantilla con formato {{CAMPO}}.

        Args:
            doc_path (str): Ruta al documento de plantilla

        Returns:
            list: Lista de campos encontrados en el orden en que aparecen en el documento
        """
        doc = Document(doc_path)
        fields = []
        field_positions = {}
        position_counter = 0

        # Patrón para buscar campos con formato {{CAMPO}}
        pattern = r'{{([^{}]+)}}'

        # Buscar en todos los párrafos
        for para in doc.paragraphs:
            matches = re.findall(pattern, para.text)
            for match in matches:
                if match not in field_positions:
                    field_positions[match] = position_counter
                    fields.append(match)
                    position_counter += 1

        # Buscar en todas las tablas
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        matches = re.findall(pattern, para.text)
                        for match in matches:
                            if match not in field_positions:
                                field_positions[match] = position_counter
                                fields.append(match)
                                position_counter += 1

        # Definir el orden correcto según el documento
        correct_order = [
            "NOMBRE", "DOMICILIO", "RFC", "EDAD", "CATEGORIA", "ADSCRIPCION", "CCT",
            "SERIE", "CARACTER", "SERVICIO", "DIAS", "DEL", "AL", "DIAGNOSTICO", "MEDICO", "MUNICIPIO"
        ]

        # Filtrar y ordenar los campos según el orden correcto
        ordered_fields = [field for field in correct_order if field in fields]

        # Añadir cualquier campo adicional que no esté en el orden predefinido
        for field in fields:
            if field not in ordered_fields:
                ordered_fields.append(field)

        return ordered_fields

    @staticmethod
    def replace_fields_in_document(doc_path, field_values, output_path):
        """
        Reemplaza los campos de la plantilla con los valores proporcionados,
        preservando el formato del texto original y aplicando formato normal al texto insertado.

        Args:
            doc_path (str): Ruta al documento de plantilla
            field_values (dict): Diccionario de campos y valores
            output_path (str): Ruta donde guardar el documento resultante
        """
        # Usar el procesador de documentos mejorado
        return SimpleDocumentProcessor.replace_fields_in_document(doc_path, field_values, output_path)

class LicenciaMedicaApp(QMainWindow):
    def __init__(self, config=None):
        super().__init__()

        # Configuración por defecto (licencias médicas)
        self.config = config or {
            'template_path': 'CERTIFICACION_DE_LICENCIAS_MEDICAS.docx',
            'titulo': 'Sistema de Licencias Médicas',
            'campos_especificos': {},
            'campos_ocultos': []
        }

        self.template_path = self.config['template_path']
        self.output_path = "output.docx"
        self.campos = {}
        self.initUI()

    def initUI(self):
        """Inicializa la interfaz de usuario moderna"""
        # Configurar ventana principal
        self.setWindowTitle(self.config['titulo'])
        self.setGeometry(100, 100, 900, 700)
        self.setStyleSheet(MAIN_WINDOW_STYLE)

        # Widget central con scroll
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        self.setCentralWidget(scroll)

        # Widget contenedor
        container = QWidget()
        container.setStyleSheet(f"background-color: {BACKGROUND_COLOR};")
        scroll.setWidget(container)

        # Layout principal
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Encabezado
        self.create_header(main_layout)

        # Verificar si existe la plantilla
        if not os.path.exists(self.template_path):
            error_label = QLabel(f"Error: No se encontró el archivo de plantilla '{self.template_path}'")
            error_label.setStyleSheet(ERROR_MESSAGE_STYLE)
            main_layout.addWidget(error_label)
            return

        # Obtener campos de la plantilla
        try:
            fields = DocumentProcessor.find_template_fields(self.template_path)

            # Contenedor para las secciones de campos
            form_container = QWidget()
            form_layout = QVBoxLayout(form_container)
            form_layout.setContentsMargins(0, 0, 0, 0)
            form_layout.setSpacing(20)

            # Agrupar campos por secciones
            self.create_personal_section(form_layout, fields)
            self.create_professional_section(form_layout, fields)
            self.create_medical_section(form_layout, fields)

            main_layout.addWidget(form_container)

            # Botones de acción
            self.create_action_buttons(main_layout)

            # Barra de estado
            self.statusBar = QStatusBar()
            self.setStatusBar(self.statusBar)
            self.statusBar.showMessage("💡 Listo para ingresar datos - Pasa el cursor sobre los campos para ver ayuda")

        except Exception as e:
            error_label = QLabel(f"Error al cargar la plantilla: {str(e)}")
            error_label.setStyleSheet(ERROR_MESSAGE_STYLE)
            main_layout.addWidget(error_label)

    def create_header(self, layout):
        """Crea el encabezado de la aplicación"""
        # Contenedor del encabezado
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 20)

        # Fila superior con flecha de regreso y título
        top_row = QHBoxLayout()

        # Botón de flecha hacia atrás más visible
        back_btn = QPushButton("◀ Menú")
        back_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {CONTENT_BACKGROUND_COLOR};
                border: 2px solid {PRIMARY_COLOR};
                color: {PRIMARY_COLOR};
                font-size: 12px;
                font-weight: bold;
                padding: 8px 15px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: {PRIMARY_COLOR};
                color: white;
            }}
        """)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.clicked.connect(self.volver_al_menu)
        back_btn.setToolTip("Volver al menú principal")
        back_btn.setFixedHeight(35)

        # Título
        title_label = QLabel(self.config['titulo'])
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(TITLE_LABEL_STYLE)

        # Espaciador para balancear el botón
        spacer = QWidget()
        spacer.setFixedWidth(80)  # Ajustar según el ancho del botón

        top_row.addWidget(back_btn)
        top_row.addWidget(title_label, 1)  # El título toma el espacio restante
        top_row.addWidget(spacer)

        header_layout.addLayout(top_row)

        # Subtítulo
        subtitle_label = QLabel("Complete los campos en el orden que aparecen en el documento")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setStyleSheet(SUBTITLE_LABEL_STYLE)
        header_layout.addWidget(subtitle_label)

        # Línea separadora
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        separator.setStyleSheet(f"background-color: {BORDER_COLOR};")
        header_layout.addWidget(separator)

        layout.addWidget(header_container)

    def create_personal_section(self, main_layout, fields):
        """Crea la sección de datos personales con estilo moderno"""
        # Crear contenedor con efecto de sombra
        container = QFrame()
        container.setObjectName("shadowContainer")
        container.setStyleSheet("""
            #shadowContainer {
                background-color: transparent;
                margin: 5px;
            }
        """)

        # Aplicar efecto de sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 3)
        container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(5, 5, 5, 5)

        # Crear grupo
        personal_group = QGroupBox("Datos Personales")
        personal_group.setStyleSheet(GROUP_BOX_STYLE)
        personal_layout = QFormLayout()
        personal_layout.setContentsMargins(15, 25, 15, 15)
        personal_layout.setSpacing(15)
        personal_group.setLayout(personal_layout)

        # Añadir grupo al contenedor
        container_layout.addWidget(personal_group)

        # Campos
        personal_fields = ["NOMBRE", "DOMICILIO", "RFC", "EDAD"]
        field_labels = {
            "NOMBRE": "Nombre completo:",
            "DOMICILIO": "Domicilio particular:",
            "RFC": "RFC:",
            "EDAD": "Edad (años):"
        }

        for field in personal_fields:
            if field in fields:
                self.add_field(personal_layout, field, field_labels.get(field, field))

        # Añadir contenedor al layout principal
        main_layout.addWidget(container)

    def create_professional_section(self, main_layout, fields):
        """Crea la sección de datos profesionales con estilo moderno"""
        # Crear contenedor con efecto de sombra
        container = QFrame()
        container.setObjectName("shadowContainer")
        container.setStyleSheet("""
            #shadowContainer {
                background-color: transparent;
                margin: 5px;
            }
        """)

        # Aplicar efecto de sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 3)
        container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(5, 5, 5, 5)

        # Crear grupo
        prof_group = QGroupBox("Datos Profesionales")
        prof_group.setStyleSheet(GROUP_BOX_STYLE)
        prof_layout = QFormLayout()
        prof_layout.setContentsMargins(15, 25, 15, 15)
        prof_layout.setSpacing(15)
        prof_group.setLayout(prof_layout)

        # Añadir grupo al contenedor
        container_layout.addWidget(prof_group)

        # Campos
        prof_fields = ["CATEGORIA", "ADSCRIPCION", "CCT"]
        field_labels = {
            "CATEGORIA": "Categoría y/o plaza:",
            "ADSCRIPCION": "Adscripción:",
            "CCT": "CCT:"
        }

        for field in prof_fields:
            if field in fields:
                self.add_field(prof_layout, field, field_labels.get(field, field))

        # Añadir contenedor al layout principal
        main_layout.addWidget(container)

    def create_medical_section(self, main_layout, fields):
        """Crea la sección de datos médicos con estilo moderno"""
        # Crear contenedor con efecto de sombra
        container = QFrame()
        container.setObjectName("shadowContainer")
        container.setStyleSheet("""
            #shadowContainer {
                background-color: transparent;
                margin: 5px;
            }
        """)

        # Aplicar efecto de sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 3)
        container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(5, 5, 5, 5)

        # Crear grupo
        medical_group = QGroupBox("Datos de Licencia Médica")
        medical_group.setStyleSheet(GROUP_BOX_STYLE)
        medical_layout = QFormLayout()
        medical_layout.setContentsMargins(15, 25, 15, 15)
        medical_layout.setSpacing(15)
        medical_group.setLayout(medical_layout)

        # Añadir grupo al contenedor
        container_layout.addWidget(medical_group)

        # Campos médicos/específicos (todos los que no son personales ni profesionales)
        personal_and_prof_fields = ["NOMBRE", "DOMICILIO", "RFC", "EDAD", "CATEGORIA", "ADSCRIPCION", "CCT"]
        medical_fields = [field for field in fields if field not in personal_and_prof_fields]

        # Etiquetas para todos los campos posibles
        field_labels = {
            # Campos de licencias médicas
            "SERIE": "No. de serie:",
            "CARACTER": "Carácter de la licencia:",
            "SERVICIO": "Tipo de servicio:",
            "DIAS_OTORGADOS": "Días otorgados (texto):",

            # Campos de cuidados maternos
            "FOLIO": "Folio:",
            "FECHA": "Fecha de emisión:",
            "ENTIDAD": "Entidad:",

            # Campos comunes
            "DIAS": "Días otorgados (número):",
            "DEL": "Fecha inicio (DD/MM/AAAA):",
            "AL": "Fecha fin (DD/MM/AAAA):",
            "DIAGNOSTICO": "Diagnóstico:",
            "MEDICO": "Médico tratante:",
            "MUNICIPIO": "Municipio:"
        }

        for field in medical_fields:
            if field in fields:
                # Usar campos especiales para fechas
                if field in ["DEL", "AL"]:
                    self.add_date_field(medical_layout, field, field_labels.get(field, field))
                # Usar campos especiales para selecciones predefinidas
                elif field == "CARACTER":
                    self.add_combo_field(medical_layout, field, field_labels.get(field, field),
                                        ["TEMPORAL", "PERMANENTE", "DEFINITIVA"])
                elif field == "SERVICIO":
                    self.add_combo_field(medical_layout, field, field_labels.get(field, field),
                                        ["CONSULTA GENERAL", "ESPECIALIDAD", "URGENCIAS"])
                # Campos normales para el resto
                else:
                    self.add_field(medical_layout, field, field_labels.get(field, field))

        # Añadir contenedor al layout principal
        main_layout.addWidget(container)

    def create_action_buttons(self, layout):
        """Crea los botones de acción con estilo moderno"""
        # Contenedor para botones
        button_container = QWidget()
        button_layout = QVBoxLayout(button_container)
        button_layout.setContentsMargins(0, 10, 0, 10)
        button_layout.setSpacing(15)

        # Primera fila de botones
        primera_fila = QHBoxLayout()

        # Botón cargar PDF
        cargar_pdf_btn = QPushButton("📄 Cargar desde PDF")
        cargar_pdf_btn.setMinimumHeight(50)
        cargar_pdf_btn.setStyleSheet(BUTTON_STYLE)
        cargar_pdf_btn.setCursor(Qt.PointingHandCursor)
        cargar_pdf_btn.clicked.connect(self.cargar_desde_pdf)
        primera_fila.addWidget(cargar_pdf_btn)

        # Botón guardar
        guardar_btn = QPushButton("💾 Guardar Documento")
        guardar_btn.setMinimumHeight(50)
        guardar_btn.setStyleSheet(BUTTON_STYLE)
        guardar_btn.setCursor(Qt.PointingHandCursor)
        guardar_btn.clicked.connect(self.guardar_documento)
        primera_fila.addWidget(guardar_btn)

        # Botón limpiar
        limpiar_btn = QPushButton("🗑️ Limpiar Campos")
        limpiar_btn.setMinimumHeight(50)
        limpiar_btn.setStyleSheet(SECONDARY_BUTTON_STYLE)
        limpiar_btn.setCursor(Qt.PointingHandCursor)
        limpiar_btn.clicked.connect(self.limpiar_campos)
        primera_fila.addWidget(limpiar_btn)

        button_layout.addLayout(primera_fila)

        layout.addWidget(button_container)

    def add_field(self, layout, field_name, label_text):
        """Añade un campo de texto al formulario con estilo moderno y tooltips de ayuda"""
        # Crear etiqueta
        label = QLabel(label_text)
        label.setFont(QFont("Arial", 10))

        # Crear campo de texto
        field = QLineEdit()
        field.setMinimumWidth(300)
        field.setMinimumHeight(35)
        field.setStyleSheet(LINE_EDIT_STYLE)
        field.textChanged.connect(lambda: self.field_changed(field_name))

        # Añadir tooltips de ayuda
        tooltips = {
            "NOMBRE": "💡 Nombre completo del trabajador tal como aparece en la licencia médica",
            "DOMICILIO": "💡 Domicilio particular del trabajador (no aparece en la licencia, debe obtenerse del expediente)",
            "RFC": "💡 Registro Federal de Contribuyentes o Cédula de Afiliación",
            "EDAD": "💡 Edad en años (no aparece en la licencia, debe obtenerse del expediente)",
            "CATEGORIA": "💡 Categoría y/o plaza del trabajador (debe obtenerse del expediente)",
            "ADSCRIPCION": "💡 Dependencia o lugar de adscripción del trabajador",
            "CCT": "💡 Clave del Centro de Trabajo",
            "SERIE": "💡 Número de serie de la licencia médica",
            "CARACTER": "💡 Carácter de la licencia: INICIAL, TEMPORAL, PERMANENTE, etc.",
            "SERVICIO": "💡 Tipo de servicio otorgado: URGENCIAS, CONSULTA GENERAL, ESPECIALIDAD",
            "DIAS": "💡 Número de días otorgados (en número)",
            "DIAS_OTORGADOS": "💡 Número de días otorgados (en letra: UNO, DOS, TRES, etc.)",
            "DEL": "💡 Fecha de inicio de la licencia en formato DD/MM/AAAA",
            "AL": "💡 Fecha de fin de la licencia en formato DD/MM/AAAA",
            "DIAGNOSTICO": "💡 Diagnóstico médico completo",
            "MEDICO": "💡 Nombre completo del médico tratante",
            "MUNICIPIO": "💡 Municipio donde se expide la licencia (generalmente DURANGO)"
        }

        if field_name in tooltips:
            field.setToolTip(tooltips[field_name])
            label.setToolTip(tooltips[field_name])

        # Guardar referencia al campo
        self.campos[field_name] = field

        # Añadir al layout
        layout.addRow(label, field)

    def add_date_field(self, layout, field_name, label_text):
        """Añade un campo de fecha al formulario"""
        # Crear etiqueta
        label = QLabel(label_text)
        label.setFont(QFont("Arial", 10))

        # Crear campo de texto (por simplicidad, usamos QLineEdit en lugar de QDateEdit)
        field = QLineEdit()
        field.setMinimumWidth(300)
        field.setMinimumHeight(35)
        field.setStyleSheet(LINE_EDIT_STYLE)
        field.setPlaceholderText("DD/MM/AAAA")
        field.textChanged.connect(lambda: self.field_changed(field_name))

        # Guardar referencia al campo
        self.campos[field_name] = field

        # Añadir al layout
        layout.addRow(label, field)

    def add_combo_field(self, layout, field_name, label_text, options):
        """Añade un campo de selección al formulario"""
        # Crear etiqueta
        label = QLabel(label_text)
        label.setFont(QFont("Arial", 10))

        # Crear campo de texto (por simplicidad, usamos QLineEdit en lugar de QComboBox)
        field = QLineEdit()
        field.setMinimumWidth(300)
        field.setMinimumHeight(35)
        field.setStyleSheet(LINE_EDIT_STYLE)
        field.setPlaceholderText(f"Ej: {options[0]}")
        field.textChanged.connect(lambda: self.field_changed(field_name))

        # Guardar referencia al campo
        self.campos[field_name] = field

        # Añadir al layout
        layout.addRow(label, field)

    def field_changed(self, field_name):
        """Maneja el evento de cambio en un campo"""
        # Actualizar barra de estado
        self.statusBar.showMessage(f"Editando campo: {field_name}")

    def guardar_documento(self):
        """Guarda el documento con los valores ingresados"""
        # Recopilar valores no vacíos
        valores = {campo: widget.text() for campo, widget in self.campos.items() if widget.text().strip()}

        if not valores:
            QMessageBox.warning(self, "Validación", "Debe completar al menos un campo")
            return

        # Preguntar dónde guardar el archivo
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Guardar Documento", self.output_path, "Documentos Word (*.docx)"
        )

        if not file_path:
            return  # Usuario canceló

        # Llamar a la función para reemplazar campos y guardar
        try:
            self.statusBar.showMessage("Guardando documento...")
            DocumentProcessor.replace_fields_in_document(self.template_path, valores, file_path)
            self.statusBar.showMessage(f"Documento guardado como '{file_path}'")
            QMessageBox.information(self, "Éxito", f"Documento guardado correctamente como '{file_path}'")
        except Exception as e:
            self.statusBar.showMessage("Error al guardar")
            QMessageBox.critical(self, "Error", f"Error al guardar el documento: {str(e)}")

    def limpiar_campos(self):
        """Limpia todos los campos del formulario"""
        reply = QMessageBox.question(
            self, "Confirmar", "¿Está seguro de que desea limpiar todos los campos?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            for widget in self.campos.values():
                widget.clear()
            self.statusBar.showMessage("Todos los campos han sido limpiados")

    def cargar_desde_pdf(self):
        """Carga datos desde un archivo PDF escaneado usando OCR"""
        try:
            # Abrir diálogo para seleccionar archivo PDF
            file_path, _ = QFileDialog.getOpenFileName(
                self,
                "Seleccionar archivo PDF de licencia médica",
                "",
                "Archivos PDF (*.pdf)"
            )

            if not file_path:
                return

            # Mostrar mensaje de procesamiento
            self.statusBar.showMessage("Procesando PDF con OCR... Por favor espere...")
            QApplication.processEvents()  # Actualizar la interfaz

            # Crear extractor de PDF
            extractor = PDFFieldExtractor()

            # Extraer campos del PDF
            campos_extraidos = extractor.extract_fields_from_pdf(file_path)

            # Mostrar diálogo de resultados
            self.mostrar_resultados_extraccion(campos_extraidos)

        except Exception as e:
            QMessageBox.critical(
                self,
                "Error al procesar PDF",
                f"No se pudo procesar el archivo PDF:\n\n{str(e)}\n\n"
                "Verifica que:\n"
                "- El archivo sea un PDF válido\n"
                "- Tengas conexión a internet\n"
                "- La API key esté configurada correctamente"
            )
            self.statusBar.showMessage("Error al procesar PDF")

    def mostrar_resultados_extraccion(self, campos_extraidos):
        """Muestra los resultados de la extracción usando un diálogo personalizado"""
        # Crear y mostrar el diálogo personalizado
        dialog = ResultadosExtraccionDialog(campos_extraidos, self)

        if dialog.exec_() == QDialog.Accepted:
            # El usuario aceptó cargar los datos
            self.cargar_campos_extraidos(campos_extraidos)

            # Separar campos para estadísticas
            campos_encontrados = {k: v for k, v in campos_extraidos.items() if v.strip()}
            campos_faltantes = {k: v for k, v in campos_extraidos.items() if not v.strip()}

            # Mostrar mensaje en la barra de estado
            self.statusBar.showMessage(
                f"✅ Datos cargados: {len(campos_encontrados)} extraídos, "
                f"{len(campos_faltantes)} por completar"
            )

            # Si hay campos faltantes, mostrar recordatorio discreto
            if campos_faltantes:
                # Crear un mensaje más amigable
                campos_faltantes_lista = list(campos_faltantes.keys())
                if len(campos_faltantes_lista) <= 3:
                    campos_texto = ", ".join(campos_faltantes_lista)
                else:
                    campos_texto = ", ".join(campos_faltantes_lista[:3]) + f" y {len(campos_faltantes_lista) - 3} más"

                QMessageBox.information(
                    self,
                    "📝 Campos pendientes",
                    f"Recuerda completar: {campos_texto}\n\n"
                    "Estos campos no estaban disponibles en el PDF y deben ser "
                    "ingresados manualmente."
                )
        else:
            # El usuario canceló
            self.statusBar.showMessage("Extracción cancelada por el usuario")

    def cargar_campos_extraidos(self, campos_extraidos):
        """Carga los campos extraídos en el formulario"""
        for campo, valor in campos_extraidos.items():
            if campo in self.campos and valor.strip():
                self.campos[campo].setText(valor)

    def volver_al_menu(self):
        """Cierra la aplicación actual para volver al menú principal"""
        self.close()

# Punto de entrada
def main():
    app = QApplication(sys.argv)

    # Aplicar estilos globales a la aplicación
    apply_app_style(app)

    # Crear y mostrar la ventana principal
    window = LicenciaMedicaApp()
    window.show()

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
