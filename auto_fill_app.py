"""
Script para rellenar automáticamente los campos de la aplicación desktop_app.py.
Este script simula la interacción del usuario con la interfaz gráfica.
"""
import sys
import time
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from desktop_app import LicenciaMedicaApp
from app_styles import apply_app_style

class AutoFillApp:
    """
    Clase para rellenar automáticamente los campos de la aplicación desktop_app.py.
    """

    def __init__(self):
        """Inicializa la aplicación y configura los datos de ejemplo."""
        # Crear la aplicación
        self.app = QApplication(sys.argv)
        apply_app_style(self.app)

        # Crear la ventana principal
        self.window = LicenciaMedicaApp()

        # Asegurarse de que se use la plantilla correcta
        self.window.template_path = "CERTIFICACION DE LICENCIAS MÉDICAS.docx"

        # Datos de ejemplo para rellenar los campos
        self.datos_ejemplo = {
            "NOMBRE": "Juan Carlos Rodríguez Méndez",
            "DOMICILIO": "Calle Reforma #123, Col. Centro, Durango, Dgo.",
            "RFC": "ROMJ850612ABC",
            "EDAD": "38",
            "CATEGORIA": "Profesor de Educación Primaria",
            "ADSCRIPCION": "Escuela Primaria Federal Benito Juárez",
            "CCT": "10DPR0456Z",
            "SERIE": "LM-2025-0012345",
            "CARACTER": "TEMPORAL",
            "SERVICIO": "CONSULTA GENERAL",
            "DIAS": "7",
            "DIAS_OTORGADOS": "7",
            "DEL": "15/05/2025",
            "AL": "21/05/2025",
            "DIAGNOSTICO": "Infección respiratoria aguda",
            "MEDICO": "Dra. María Elena Sánchez Gómez",
            "MUNICIPIO": "Durango"
        }

        # Mostrar la ventana
        self.window.show()

    def auto_fill(self):
        """Rellena automáticamente los campos de la aplicación."""
        print("Rellenando automáticamente los campos...")

        # Obtener los campos de la interfaz
        campos = self.window.campos

        # Contador para el temporizador
        self.current_field_index = 0
        self.field_keys = list(self.datos_ejemplo.keys())

        # Configurar un temporizador para simular la escritura campo por campo
        self.timer = QTimer()
        self.timer.timeout.connect(self.fill_next_field)
        self.timer.start(500)  # Llenar un campo cada 500 ms

    def fill_next_field(self):
        """Llena el siguiente campo en la secuencia."""
        if self.current_field_index < len(self.field_keys):
            field_key = self.field_keys[self.current_field_index]

            # Verificar si el campo existe en la interfaz
            if field_key in self.window.campos:
                # Obtener el valor para este campo
                value = self.datos_ejemplo[field_key]

                # Establecer el valor en el campo
                self.window.campos[field_key].setText(value)

                # Actualizar la barra de estado
                self.window.statusBar.showMessage(f"Campo '{field_key}' establecido como '{value}'")

                print(f"Campo '{field_key}' rellenado con '{value}'")
            else:
                print(f"Campo '{field_key}' no encontrado en la interfaz")

            # Avanzar al siguiente campo
            self.current_field_index += 1
        else:
            # Todos los campos han sido rellenados
            self.timer.stop()
            print("\nTodos los campos han sido rellenados.")

            # Actualizar la barra de estado
            self.window.statusBar.showMessage("Todos los campos han sido rellenados. Puedes guardar el documento manualmente.")

            print("\nLa aplicación permanecerá abierta para que puedas revisar los datos.")
            print("Presiona el botón 'Guardar' cuando estés listo para guardar el documento.")
            print("Cierra la ventana manualmente cuando hayas terminado.")

    def run(self):
        """Ejecuta la aplicación y la simulación de relleno automático."""
        # Iniciar la simulación después de un breve retraso
        QTimer.singleShot(1000, self.auto_fill)

        # Ejecutar el bucle de eventos
        return self.app.exec_()

if __name__ == "__main__":
    # Crear y ejecutar el auto-rellenador
    auto_filler = AutoFillApp()
    sys.exit(auto_filler.run())
