"""
Aplicación principal del sistema de certificaciones médicas.
Integra el selector de plantillas con las interfaces específicas.
"""
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QObject, pyqtSignal

from selector_plantilla import SelectorPlantilla
from desktop_app import LicenciaMedicaApp
from app_styles import apply_app_style

class ControladorPrincipal(QObject):
    """
    Controlador principal que maneja la navegación entre ventanas.
    """

    def __init__(self):
        super().__init__()
        self.selector = None
        self.app_licencias = None
        self.app_maternos = None

    def iniciar(self):
        """Inicia la aplicación mostrando el selector de plantillas."""
        self.mostrar_selector()

    def mostrar_selector(self):
        """Muestra la ventana de selección de plantillas."""
        # Si ya existe un selector, solo lo mostramos
        if self.selector is None:
            self.selector = SelectorPlantilla()
            self.selector.plantilla_seleccionada.connect(self.on_plantilla_seleccionada)

        self.selector.show()
        self.selector.raise_()  # Traer al frente
        self.selector.activateWindow()  # Activar la ventana

    def on_plantilla_seleccionada(self, tipo_plantilla):
        """
        Maneja la selección de plantilla y abre la aplicación correspondiente.

        Args:
            tipo_plantilla (str): 'licencias' o 'maternos'
        """
        # Ocultar el selector pero no cerrarlo
        self.selector.hide()

        if tipo_plantilla == "licencias":
            self.abrir_app_licencias()
        elif tipo_plantilla == "maternos":
            self.abrir_app_maternos()
    
    def abrir_app_licencias(self):
        """Abre la aplicación de licencias médicas."""
        # Configurar para licencias médicas
        config_licencias = {
            'template_path': 'CERTIFICACION_DE_LICENCIAS_MEDICAS.docx',
            'titulo': 'Certificación de Licencias Médicas',
            'campos_especificos': {
                'SERIE': 'Número de serie de la licencia médica',
                'CARACTER': 'Carácter de la licencia (INICIAL, TEMPORAL, etc.)',
                'SERVICIO': 'Tipo de servicio otorgado',
                'DIAS_OTORGADOS': 'Días otorgados en letra (UNO, DOS, TRES, etc.)'
            },
            'campos_ocultos': ['FOLIO', 'FECHA', 'DIAS', 'ENTIDAD']
        }

        self.app_licencias = LicenciaMedicaApp(config_licencias)

        # Conectar el evento de cierre para volver al selector
        self.app_licencias.closeEvent = lambda event: self.on_app_closed(event, self.app_licencias)

        self.app_licencias.show()

    def abrir_app_maternos(self):
        """Abre la aplicación de cuidados maternos."""
        # Configurar para cuidados maternos
        config_maternos = {
            'template_path': 'CERTIFICACION DE CUIDADOS MATERNOS.docx',
            'titulo': 'Certificación de Cuidados Maternos',
            'campos_especificos': {
                'FOLIO': 'Número de folio del documento',
                'FECHA': 'Fecha de emisión del documento',
                'DIAS': 'Días otorgados (número)',
                'ENTIDAD': 'Entidad federativa'
            },
            'campos_ocultos': ['SERIE', 'CARACTER', 'SERVICIO', 'DIAS_OTORGADOS']
        }

        self.app_maternos = LicenciaMedicaApp(config_maternos)

        # Conectar el evento de cierre para volver al selector
        self.app_maternos.closeEvent = lambda event: self.on_app_closed(event, self.app_maternos)

        self.app_maternos.show()

    def on_app_closed(self, event, app):
        """Maneja el cierre de una aplicación y vuelve al selector."""
        # Aceptar el evento de cierre
        event.accept()

        # Mostrar el selector nuevamente
        self.mostrar_selector()

def main():
    """Función principal de la aplicación."""
    app = QApplication(sys.argv)
    
    # Aplicar estilos globales
    apply_app_style(app)
    
    # Crear y iniciar el controlador principal
    controlador = ControladorPrincipal()
    controlador.iniciar()
    
    # Ejecutar la aplicación
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
