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
        "NOMBRE": "Nombre completo del paciente",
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

def simple_guided_fill():
    """
    Versión simplificada del sistema guiado para rellenar la plantilla.
    Diseñado para ser muy fácil de usar.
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
    
    print("=" * 60)
    print("  SISTEMA DE LLENADO DE DOCUMENTOS - VERSIÓN SIMPLIFICADA")
    print("=" * 60)
    print(f"Se encontraron {len(fields)} campos en la plantilla.")
    print("Te guiaré paso a paso para rellenar cada campo.")
    print("Simplemente escribe el valor para cada campo cuando se te solicite.")
    print("Si deseas dejar un campo en blanco, simplemente presiona Enter.")
    print("=" * 60)
    
    # Diccionario para almacenar los valores de los campos
    field_values = {}
    
    # Guiar al usuario a través de cada campo
    for i, field in enumerate(fields, 1):
        description = get_field_description(field)
        
        print(f"\nCampo {i} de {len(fields)}: {description}")
        value = input("> ").strip()
        
        if value:
            # Confirmar el valor
            print(f"Has ingresado: '{value}'")
            confirm = input("¿Es correcto? (s/n): ").strip().lower()
            
            if confirm in ["s", "si", "sí", "yes", ""]:
                field_values[field] = value
                print(f"✓ Campo guardado correctamente.")
            else:
                print("Vamos a intentarlo de nuevo.")
                i -= 1  # Retroceder para volver a pedir este campo
        else:
            print("Campo dejado en blanco.")
    
    # Mostrar resumen
    print("\n" + "=" * 60)
    print("  RESUMEN DE CAMPOS RELLENADOS")
    print("=" * 60)
    
    for field in fields:
        description = get_field_description(field)
        if field in field_values:
            print(f"✓ {description}: {field_values[field]}")
        else:
            print(f"□ {description}: [en blanco]")
    
    # Confirmar guardado
    print("\n" + "=" * 60)
    confirm = input("¿Desea guardar el documento con estos valores? (s/n): ").strip().lower()
    
    if confirm in ["s", "si", "sí", "yes", ""]:
        replace_fields_in_document(template_path, field_values, output_path)
        print("\n¡PROCESO COMPLETADO!")
        print(f"Documento guardado como '{output_path}'")
    else:
        print("\nProceso cancelado. No se ha guardado ningún documento.")

if __name__ == "__main__":
    simple_guided_fill()
