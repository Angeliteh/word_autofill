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

def get_field_description(field):
    """
    Devuelve una descripción amigable para el campo.
    
    Args:
        field (str): Nombre del campo
        
    Returns:
        str: Descripción amigable del campo
    """
    descriptions = {
        "NOMBRE": "Nombre completo",
        "DOMICILIO": "Dirección completa",
        "RFC": "RFC (formato: XXXX000000XXX)",
        "EDAD": "Edad (en años)",
        "CATEGORIA": "Categoría profesional",
        "ADSCRIPCION": "Lugar de adscripción",
        "CCT": "Clave del Centro de Trabajo (CCT)",
        "SISTEMA": "Sistema (FEDERAL, ESTATAL, etc.)",
        "SERIE": "Número de serie",
        "CARACTER": "Carácter (TEMPORAL, PERMANENTE, etc.)",
        "SERVICIO": "Tipo de servicio médico",
        "DIAS": "Número de días",
        "DEL": "Fecha de inicio (formato: DD/MM/AAAA)",
        "AL": "Fecha de fin (formato: DD/MM/AAAA)",
        "DIAGNOSTICO": "Diagnóstico médico",
        "MEDICO": "Nombre del médico",
        "ENTIDAD": "Entidad federativa",
        "MUNICIPIO": "Municipio"
    }
    
    return descriptions.get(field, f"Valor para {field}")

def guided_fill():
    """
    Guía al usuario paso a paso para rellenar cada campo de la plantilla.
    """
    template_path = "plantilla.docx"
    output_path = "output.docx"
    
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
    
    print(f"Se encontraron {len(fields)} campos en la plantilla.")
    print("Te guiaré paso a paso para rellenar cada campo.")
    print("Presiona Enter sin escribir nada para dejar un campo en blanco.")
    print("Escribe 'salir' en cualquier momento para cancelar.")
    print()
    
    # Diccionario para almacenar los valores de los campos
    field_values = {}
    
    # Guiar al usuario a través de cada campo
    for i, field in enumerate(fields, 1):
        description = get_field_description(field)
        print(f"Campo {i}/{len(fields)}: {description} ({{{{field}}}}):")
        value = input("> ").strip()
        
        if value.lower() == "salir":
            print("Proceso cancelado.")
            return
        
        if value:
            field_values[field] = value
            print(f"Campo '{field}' establecido como '{value}'")
        else:
            print(f"Campo '{field}' dejado en blanco.")
        
        print()
    
    # Mostrar resumen
    print("Resumen de los campos rellenados:")
    for field in fields:
        if field in field_values:
            print(f"- {{{{{field}}}}} = {field_values[field]}")
        else:
            print(f"- {{{{{field}}}}} = [en blanco]")
    
    # Confirmar guardado
    print("\n¿Desea guardar el documento con estos valores? (s/n):")
    confirm = input("> ").strip().lower()
    
    if confirm == 's':
        replace_fields_in_document(template_path, field_values, output_path)
        print(f"\n¡Proceso completado! Documento guardado como '{output_path}'")
    else:
        print("Proceso cancelado. No se ha guardado ningún documento.")

if __name__ == "__main__":
    guided_fill()
