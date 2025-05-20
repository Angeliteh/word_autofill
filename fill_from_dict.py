import re
import os
from docx import Document

def find_template_fields(doc_path):
    """
    Examina un documento Word y encuentra todos los campos de plantilla con formato {{CAMPO}}.
    
    Args:
        doc_path (str): Ruta al documento de plantilla
        
    Returns:
        list: Lista de campos encontrados
    """
    doc = Document(doc_path)
    fields = set()
    
    # Patrón para buscar campos con formato {{CAMPO}}
    pattern = r'{{([^{}]+)}}'
    
    # Buscar en todos los párrafos
    for para in doc.paragraphs:
        matches = re.findall(pattern, para.text)
        for match in matches:
            fields.add(match)
    
    # Buscar en todas las tablas
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    matches = re.findall(pattern, para.text)
                    for match in matches:
                        fields.add(match)
    
    return sorted(list(fields))

def replace_fields_in_document(doc_path, field_values, output_path):
    """
    Reemplaza los campos de la plantilla con los valores proporcionados.
    
    Args:
        doc_path (str): Ruta al documento de plantilla
        field_values (dict): Diccionario de campos y valores
        output_path (str): Ruta donde guardar el documento resultante
    """
    doc = Document(doc_path)
    
    # Reemplazar en párrafos
    for para in doc.paragraphs:
        for field, value in field_values.items():
            if f"{{{{{field}}}}}" in para.text:
                para.text = para.text.replace(f"{{{{{field}}}}}", value)
    
    # Reemplazar en tablas
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    for field, value in field_values.items():
                        if f"{{{{{field}}}}}" in para.text:
                            para.text = para.text.replace(f"{{{{{field}}}}}", value)
    
    # Guardar el documento resultante
    doc.save(output_path)
    print(f"Documento guardado como '{output_path}'")

def fill_from_dictionary(template_path, data_dict, output_path):
    """
    Rellena una plantilla con datos de un diccionario.
    
    Args:
        template_path (str): Ruta al documento de plantilla
        data_dict (dict): Diccionario con los datos para rellenar
        output_path (str): Ruta donde guardar el documento resultante
    """
    # Verificar que la plantilla existe
    if not os.path.exists(template_path):
        print(f"Error: No se encontró el archivo de plantilla '{template_path}'")
        return
    
    # Encontrar campos en la plantilla
    fields = find_template_fields(template_path)
    
    if not fields:
        print("No se encontraron campos en la plantilla.")
        print("Los campos deben tener el formato {{CAMPO}}.")
        return
    
    print(f"Se encontraron {len(fields)} campos en la plantilla:")
    for field in fields:
        print(f"- {{{{{field}}}}}")
    
    # Verificar qué campos del diccionario existen en la plantilla
    found_fields = []
    missing_fields = []
    
    for field in fields:
        if field in data_dict:
            found_fields.append(field)
        else:
            missing_fields.append(field)
    
    # Mostrar campos encontrados y faltantes
    if found_fields:
        print(f"\nSe encontraron {len(found_fields)} campos en el diccionario que coinciden con la plantilla:")
        for field in found_fields:
            print(f"- {{{{{field}}}}} = {data_dict[field]}")
    
    if missing_fields:
        print(f"\nAdvertencia: Hay {len(missing_fields)} campos en la plantilla que no están en el diccionario:")
        for field in missing_fields:
            print(f"- {{{{{field}}}}}")
    
    # Verificar si hay campos en el diccionario que no están en la plantilla
    extra_fields = [field for field in data_dict if field not in fields]
    if extra_fields:
        print(f"\nAdvertencia: Hay {len(extra_fields)} campos en el diccionario que no están en la plantilla:")
        for field in extra_fields:
            print(f"- {field} = {data_dict[field]}")
    
    # Reemplazar los campos y guardar el documento
    replace_fields_in_document(template_path, data_dict, output_path)
    print(f"\n¡Proceso completado! Documento guardado como '{output_path}'")

if __name__ == "__main__":
    # Diccionario de ejemplo con los datos
    datos = {
        "NOMBRE": "Ángel Espinoza",
        "DOMICILIO": "Calle Falsa 123",
        "RFC": "ESP123456ABC",
        "EDAD": "28",
        "CATEGORIA": "Docente",
        "ADSCRIPCION": "Secundaria Técnica 5",
        "CCT": "12DZT0034M",
        "SISTEMA": "FEDERAL",
        "SERIE": "0011223344",
        "CARACTER": "TEMPORAL",
        "SERVICIO": "CONSULTA GENERAL",
        "DIAS": "7",
        "DEL": "01/05/2025",
        "AL": "07/05/2025",
        "DIAGNOSTICO": "Gripe severa",
        "MEDICO": "Dr. Juan Pérez",
        "ENTIDAD": "DURANGO",
        "MUNICIPIO": "Durango"
    }
    
    # Ruta de la plantilla y del archivo de salida
    template_path = "plantilla.docx"
    output_path = "output.docx"
    
    # Rellenar la plantilla con los datos del diccionario
    fill_from_dictionary(template_path, datos, output_path)
