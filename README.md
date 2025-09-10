# Sistema de Certificaciones Médicas

Aplicación de escritorio para rellenar automáticamente documentos médicos en formato Word (.docx), incluyendo licencias médicas y cuidados maternos. Reemplaza campos con formato `{{CAMPO}}` con valores proporcionados por el usuario o extraídos automáticamente desde PDFs escaneados usando OCR.

## Características

- **🏥 Múltiples tipos de certificaciones**: Licencias médicas y cuidados maternos
- **🔍 Extracción automática con OCR**: Extrae datos de PDFs escaneados usando API de OCR
- **🎨 Interfaz gráfica moderna e intuitiva** con selector de plantillas
- **📝 Reemplazo automático de campos** en documentos Word
- **🎯 Preservación del formato original** del documento (incluidos encabezados, pies de página e imágenes)
- **✨ Formato consistente** para los valores insertados
- **💡 Ayudas contextuales** con tooltips informativos
- **📊 Diálogo visual de resultados** para extracción OCR
- **🔄 Interfaz unificada** que se adapta según el tipo de certificación

## Estructura del Proyecto

### Archivos Principales
- `app_principal.py`: **Aplicación principal** - Punto de entrada con selector de plantillas
- `selector_plantilla.py`: Interfaz de selección de tipo de certificación
- `desktop_app.py`: Aplicación configurable para diferentes tipos de certificaciones
- `custom_dialogs.py`: Diálogos personalizados para resultados de OCR

### Procesamiento de Documentos
- `simple_document_processor.py`: Procesador de documentos que preserva el formato original
- `pdf_field_extractor.py`: Extractor de campos desde PDFs usando OCR API

### Estilos y Configuración
- `app_styles.py`: Estilos modernos para la interfaz gráfica
- `.env`: Configuración de API key para OCR (no incluido en el repositorio)

### Herramientas y Análisis
- `analizar_plantilla_maternos.py`: Herramienta para analizar plantillas y comparar campos
- `auto_fill_app.py`: Script para rellenar automáticamente los campos (para pruebas)

### Documentación
- `README.md`: Documentación principal del proyecto
- `FUTURAS_IMPLEMENTACIONES.md`: Lista de mejoras y funcionalidades futuras
- `INSTRUCCIONES_EJECUTABLE.md`: Guía para crear y distribuir el ejecutable

## Requisitos

- Python 3.6 o superior
- Bibliotecas:
  - python-docx
  - PyQt5

## Instalación

1. Clonar el repositorio
2. Instalar las dependencias:

```bash
pip install python-docx PyQt5
```

## Uso

### Uso Normal

1. **Ejecutar la aplicación principal**:

```bash
python app_principal.py
```

2. **Seleccionar tipo de certificación**:
   - 📋 Licencias Médicas
   - 🤱 Cuidados Maternos

3. **Ingresar datos**:
   - Manualmente en los campos correspondientes
   - O cargar desde PDF usando el botón "📄 Cargar desde PDF"

4. **Guardar documento**: Hacer clic en "💾 Guardar Documento"

### Uso con Extracción OCR

1. Hacer clic en "📄 Cargar desde PDF"
2. Seleccionar el archivo PDF escaneado
3. Esperar a que se procese con OCR
4. Revisar los resultados en el diálogo visual
5. Hacer clic en "✅ Cargar Datos" para llenar los campos automáticamente
6. Completar manualmente los campos faltantes
7. Guardar el documento

### Uso con Auto-Rellenado (para pruebas)

Para probar la aplicación con datos de ejemplo:

```bash
python auto_fill_app.py
```

### Uso de Aplicaciones Individuales

También puedes ejecutar las aplicaciones por separado:

```bash
# Solo licencias médicas
python desktop_app.py

# Solo selector de plantillas
python selector_plantilla.py
```

## Plantilla

La aplicación utiliza la plantilla "CERTIFICACION DE LICENCIAS MÉDICAS.docx" que debe estar en el mismo directorio que la aplicación. Esta plantilla contiene campos con formato {{CAMPO}} que serán reemplazados por los valores ingresados por el usuario.

Los campos disponibles son:

- **NOMBRE**: Nombre completo del trabajador
- **DOMICILIO**: Domicilio particular del trabajador
- **RFC**: Registro Federal de Contribuyentes
- **EDAD**: Edad en años
- **CATEGORIA**: Categoría y/o plaza del trabajador
- **ADSCRIPCION**: Lugar de adscripción
- **CCT**: Clave del Centro de Trabajo
- **SERIE**: Número de serie de la licencia médica
- **CARACTER**: Carácter de la licencia (TEMPORAL, PERMANENTE, DEFINITIVA)
- **SERVICIO**: Tipo de servicio otorgado (CONSULTA GENERAL, ESPECIALIDAD, URGENCIAS)
- **DIAS**: Número de días otorgados (en número)
- **DIAS_OTORGADOS**: Número de días otorgados (en texto)
- **DEL**: Fecha de inicio de la licencia (DD/MM/AAAA)
- **AL**: Fecha de fin de la licencia (DD/MM/AAAA)
- **DIAGNOSTICO**: Diagnóstico médico
- **MEDICO**: Nombre del médico tratante
- **MUNICIPIO**: Municipio donde se expide la licencia

## Formato del Documento

El sistema está diseñado para preservar el formato original del documento, incluyendo:

- Encabezados y pies de página con imágenes de fondo (membrete)
- Formato de texto (negrita, cursiva, etc.)
- Formato de párrafos y tablas

Los valores insertados en los campos siempre aparecerán sin formato (sin negrita), mientras que las etiquetas del documento mantendrán su formato original.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT.
