"""
Script para auto-rellenar la aplicación de cuidados maternos con datos de prueba.
"""
import sys
import time
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from app_principal import ControladorPrincipal
from desktop_app import LicenciaMedicaApp

class AutoFillMaternos:
    """
    Clase para auto-rellenar la aplicación de cuidados maternos con datos de prueba.
    """
    
    def __init__(self):
        self.app = None
        self.datos_prueba = {
            'NOMBRE': 'MARIA GUADALUPE HERNANDEZ LOPEZ',
            'DOMICILIO': 'CALLE REVOLUCIÓN #456, COL. CENTRO, DURANGO, DGO.',
            'RFC': 'HELM850315ABC',
            'EDAD': '38',
            'CATEGORIA': 'DOCENTE DE EDUCACION PREESCOLAR',
            'ADSCRIPCION': 'SECRETARIA DE EDUCACION DEL ESTADO DE DURANGO',
            'CCT': '010-305-00',
            'FOLIO': 'CM-2024-001234',
            'FECHA': '15/12/2024',
            'DIAS': '30',
            'DEL': '16/12/2024',
            'AL': '14/01/2025',
            'DIAGNOSTICO': 'CUIDADOS MATERNOS POST-PARTO',
            'MEDICO': 'DRA. PATRICIA MORALES GUTIERREZ',
            'ENTIDAD': 'DURANGO',
            'MUNICIPIO': 'DURANGO'
        }
    
    def iniciar_auto_fill(self):
        """Inicia el proceso de auto-rellenado."""
        print("🤱 Iniciando auto-rellenado para Cuidados Maternos...")
        print("=" * 50)
        
        # Crear aplicación Qt
        app = QApplication(sys.argv)
        
        # Configuración para cuidados maternos
        config_maternos = {
            'template_path': 'CERTIFICACION DE CUIDADOS MATERNOS.docx',
            'titulo': 'Certificación de Cuidados Maternos - DATOS DE PRUEBA',
            'campos_especificos': {
                'FOLIO': 'Número de folio del documento',
                'FECHA': 'Fecha de emisión del documento',
                'DIAS': 'Días otorgados (número)',
                'ENTIDAD': 'Entidad federativa'
            },
            'campos_ocultos': ['SERIE', 'CARACTER', 'SERVICIO', 'DIAS_OTORGADOS']
        }
        
        # Crear la aplicación de cuidados maternos
        self.app = LicenciaMedicaApp(config_maternos)
        self.app.show()
        
        # Programar el auto-rellenado después de que se muestre la ventana
        QTimer.singleShot(1000, self.rellenar_campos)
        
        # Ejecutar la aplicación
        sys.exit(app.exec_())
    
    def rellenar_campos(self):
        """Rellena automáticamente todos los campos con datos de prueba."""
        print("📝 Rellenando campos automáticamente...")
        
        campos_rellenados = 0
        campos_no_encontrados = []
        
        for campo, valor in self.datos_prueba.items():
            if campo in self.app.campos:
                self.app.campos[campo].setText(valor)
                print(f"✅ {campo}: {valor}")
                campos_rellenados += 1
                
                # Pequeña pausa para simular escritura natural
                QApplication.processEvents()
                time.sleep(0.1)
            else:
                campos_no_encontrados.append(campo)
                print(f"❌ Campo no encontrado: {campo}")
        
        print("\n" + "=" * 50)
        print(f"📊 Resumen del auto-rellenado:")
        print(f"   ✅ Campos rellenados: {campos_rellenados}")
        print(f"   ❌ Campos no encontrados: {len(campos_no_encontrados)}")
        
        if campos_no_encontrados:
            print(f"   📋 Campos faltantes: {', '.join(campos_no_encontrados)}")
        
        print("\n💡 Los datos han sido rellenados automáticamente.")
        print("   Puedes revisar y modificar cualquier campo si es necesario.")
        print("   Haz clic en 'Guardar Documento' cuando estés listo.")
        
        # Actualizar la barra de estado
        if hasattr(self.app, 'statusBar'):
            self.app.statusBar.showMessage(
                f"✅ Auto-rellenado completado: {campos_rellenados} campos rellenados"
            )

def main():
    """Función principal."""
    print("🏥 Sistema de Certificaciones Médicas - Auto-rellenado")
    print("📋 Tipo: Cuidados Maternos")
    print("🔄 Modo: Datos de prueba automáticos")
    print()
    
    auto_fill = AutoFillMaternos()
    auto_fill.iniciar_auto_fill()

if __name__ == "__main__":
    main()
