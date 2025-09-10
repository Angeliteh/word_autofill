"""
Procesador de documentos simplificado que garantiza un formato consistente
para todos los valores insertados.
"""
import os
import shutil
from docx import Document

class SimpleDocumentProcessor:
    """
    Clase para procesar documentos Word y reemplazar campos con un formato consistente.
    """

    @staticmethod
    def replace_fields_in_document(template_path, field_values, output_path):
        """
        Reemplaza los campos en el documento con un formato consistente.

        Args:
            template_path (str): Ruta al documento de plantilla
            field_values (dict): Diccionario con los valores para los campos
            output_path (str): Ruta donde guardar el documento resultante

        Returns:
            bool: True si el proceso fue exitoso, False en caso contrario
        """
        try:
            print("Iniciando reemplazo de campos...")
            print(f"Plantilla: {template_path}")
            print(f"Archivo de salida: {output_path}")

            # Hacer una copia del documento original para preservar la estructura
            print("Copiando documento original...")
            shutil.copy2(template_path, output_path)

            # Abrir la copia para edición
            print("Abriendo documento para edición...")
            doc = Document(output_path)

            # Verificar encabezados y pies de página
            print("Verificando encabezados y pies de página...")
            for i, section in enumerate(doc.sections):
                if section.header:
                    print(f"  - Sección {i+1}: Encabezado encontrado")
                if section.footer:
                    print(f"  - Sección {i+1}: Pie de página encontrado")

            # Enfoque simplificado: para cada párrafo, identificar los campos y reemplazarlos
            # manteniendo el formato original del texto y aplicando formato normal a los valores
            print("Procesando párrafos...")
            for para in doc.paragraphs:
                SimpleDocumentProcessor._process_paragraph(para, field_values)

            # Procesar tablas
            print("Procesando tablas...")
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for para in cell.paragraphs:
                            SimpleDocumentProcessor._process_paragraph(para, field_values)

            # Procesar encabezados y pies de página
            print("Procesando encabezados y pies de página...")
            for section in doc.sections:
                if section.header:
                    for para in section.header.paragraphs:
                        SimpleDocumentProcessor._process_paragraph(para, field_values)
                if section.footer:
                    for para in section.footer.paragraphs:
                        SimpleDocumentProcessor._process_paragraph(para, field_values)

            # Guardar el documento
            print("Guardando documento...")
            doc.save(output_path)
            print("Documento guardado exitosamente.")
            return True

        except Exception as e:
            print(f"Error al reemplazar campos: {str(e)}")
            return False

    @staticmethod
    def _process_paragraph(para, field_values):
        """
        Procesa un párrafo para reemplazar campos manteniendo el formato adecuado.

        Args:
            para: Párrafo a procesar
            field_values: Diccionario con los valores para los campos
        """
        # Verificar si hay campos en este párrafo
        has_fields = False
        for field in field_values:
            if f"{{{{{field}}}}}" in para.text:
                has_fields = True
                break

        if not has_fields:
            return

        # Analizar el formato de cada run en el párrafo original
        run_formats = []
        for i, run in enumerate(para.runs):
            run_formats.append({
                'text': run.text,
                'bold': run.bold,
                'italic': run.italic,
                'underline': run.underline
            })

        # Verificar si todos los runs tienen el mismo formato (todos en negrita o todos sin negrita)
        all_bold = all(rf['bold'] for rf in run_formats if rf['bold'] is not None)
        none_bold = all(not rf['bold'] for rf in run_formats if rf['bold'] is not None)

        # Si todos los runs tienen el mismo formato, usamos un enfoque simplificado
        if all_bold or none_bold:
            # Obtener el texto completo del párrafo
            original_text = para.text

            # Buscar todos los campos en el texto
            field_positions = []
            for field in field_values.keys():
                field_pattern = f"{{{{{field}}}}}"
                start = 0
                while True:
                    pos = original_text.find(field_pattern, start)
                    if pos == -1:
                        break
                    field_positions.append((pos, pos + len(field_pattern), field))
                    start = pos + 1

            # Ordenar las posiciones de los campos
            field_positions.sort()

            # Si no hay campos, no hacer nada
            if not field_positions:
                return

            # Dividir el texto en partes: texto original y campos
            parts = []
            last_end = 0
            for start, end, field in field_positions:
                # Añadir texto antes del campo
                if start > last_end:
                    parts.append((original_text[last_end:start], all_bold))

                # Añadir el valor del campo (siempre sin formato)
                parts.append((field_values[field], False))

                # Actualizar la posición final
                last_end = end

            # Añadir texto después del último campo
            if last_end < len(original_text):
                parts.append((original_text[last_end:], all_bold))

            # Limpiar el párrafo
            para.clear()

            # Reconstruir el párrafo con las partes
            for text, is_bold in parts:
                run = para.add_run(text)
                run.bold = is_bold

        # Si el párrafo tiene formato mixto, necesitamos un enfoque más detallado
        else:
            # Caso especial para párrafos con formato mixto (como etiquetas en negrita y valores sin negrita)
            # Identificar etiquetas comunes
            labels = ["NOMBRE:", "DOMICILIO PARTICULAR:", "RFC:", "EDAD:", "CATEGORIA Y/O PLAZA:",
                     "ADSCRIPCION:", "C.C.T", "SISTEMA:", "No. DE SERIE:", "CARÁCTER DE LA LICENCIA:",
                     "TIPO DE SERVICIO OTORGADO:", "DÍAS OTORGADOS:", "PERIODO:", "DEL", "AL",
                     "DIAGNÓSTICO(S):", "MÉDICO TRATANTE:", "ENTIDAD:", "MUNICIPIO:"]

            # Obtener el texto completo del párrafo
            original_text = para.text

            # Buscar todos los campos en el texto
            field_positions = []
            for field in field_values.keys():
                field_pattern = f"{{{{{field}}}}}"
                start = 0
                while True:
                    pos = original_text.find(field_pattern, start)
                    if pos == -1:
                        break
                    field_positions.append((pos, pos + len(field_pattern), field))
                    start = pos + 1

            # Ordenar las posiciones de los campos
            field_positions.sort()

            # Si no hay campos, no hacer nada
            if not field_positions:
                return

            # Dividir el texto en partes
            parts = []
            last_end = 0
            for start, end, field in field_positions:
                # Añadir texto antes del campo
                if start > last_end:
                    before_text = original_text[last_end:start]

                    # Verificar si este texto contiene alguna etiqueta
                    is_label = False
                    for label in labels:
                        if label in before_text:
                            is_label = True
                            break

                    parts.append((before_text, is_label))

                # Añadir el valor del campo (siempre sin formato)
                parts.append((field_values[field], False))

                # Actualizar la posición final
                last_end = end

            # Añadir texto después del último campo
            if last_end < len(original_text):
                after_text = original_text[last_end:]

                # Verificar si este texto contiene alguna etiqueta
                is_label = False
                for label in labels:
                    if label in after_text:
                        is_label = True
                        break

                parts.append((after_text, is_label))

            # Limpiar el párrafo
            para.clear()

            # Reconstruir el párrafo con las partes
            for text, is_label in parts:
                run = para.add_run(text)
                run.bold = is_label

def fill_document_with_example_data():
    """
    Rellena el documento de certificación con datos de ejemplo.
    """
    # Ruta de la plantilla y del archivo de salida
    template_path = "CERTIFICACION DE LICENCIAS MÉDICAS.docx"
    output_path = "certificacion_ejemplo_simple.docx"

    # Verificar que la plantilla existe
    if not os.path.exists(template_path):
        print(f"Error: No se encontró el archivo de plantilla '{template_path}'")
        return

    # Datos de ejemplo para rellenar el documento
    datos_ejemplo = {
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

    # Mostrar los datos que se van a utilizar
    print("Rellenando documento con los siguientes datos:")
    for campo, valor in datos_ejemplo.items():
        print(f"- {campo}: {valor}")

    # Reemplazar los campos en el documento
    result = SimpleDocumentProcessor.replace_fields_in_document(
        template_path, datos_ejemplo, output_path
    )

    if result:
        print(f"\n¡Documento rellenado exitosamente!")
        print(f"Archivo guardado como: {output_path}")
    else:
        print(f"\nError al rellenar el documento.")

if __name__ == "__main__":
    fill_document_with_example_data()
