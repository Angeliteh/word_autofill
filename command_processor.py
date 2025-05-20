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

def process_command(command, valid_fields):
    """
    Procesa un comando del usuario con formato "campo valor".
    
    Args:
        command (str): Comando del usuario
        valid_fields (list): Lista de campos válidos en la plantilla
        
    Returns:
        tuple: (campo, valor) si el comando es válido, (None, None) si no lo es
    """
    # Dividir el comando en palabras
    words = command.strip().split()
    
    if len(words) < 2:
        print("Error: El comando debe tener al menos un campo y un valor.")
        return None, None
    
    # El primer elemento es el campo, el resto es el valor
    field = words[0].upper()
    value = " ".join(words[1:])
    
    # Verificar si el campo existe en la plantilla
    if field not in [f.upper() for f in valid_fields]:
        print(f"Error: El campo '{field}' no existe en la plantilla.")
        print(f"Campos disponibles: {', '.join(valid_fields)}")
        return None, None
    
    # Encontrar el campo original con la capitalización correcta
    for valid_field in valid_fields:
        if valid_field.upper() == field:
            field = valid_field
            break
    
    return field, value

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

def main():
    """
    Función principal que coordina el proceso de rellenar la plantilla.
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
    
    print(f"Se encontraron {len(fields)} campos en la plantilla:")
    for field in fields:
        print(f"- {{{{{field}}}}}")
    
    # Diccionario para almacenar los valores de los campos
    field_values = {}
    
    # Bucle interactivo para procesar comandos
    print("\nIngrese comandos con formato 'campo valor' (o 'salir' para terminar):")
    while True:
        command = input("> ").strip()
        
        if command.lower() == "salir":
            break
        
        if command.lower() == "guardar":
            if not field_values:
                print("No hay valores para guardar. Ingrese al menos un campo.")
            else:
                # Mostrar campos pendientes
                pending_fields = [field for field in fields if field not in field_values]
                if pending_fields:
                    print(f"Advertencia: Hay {len(pending_fields)} campos sin rellenar:")
                    for field in pending_fields:
                        print(f"- {{{{{field}}}}}")
                    
                    confirm = input("¿Desea guardar de todos modos? (s/n): ").strip().lower()
                    if confirm != 's':
                        continue
                
                replace_fields_in_document(template_path, field_values, output_path)
                break
        
        field, value = process_command(command, fields)
        if field is not None:
            field_values[field] = value
            print(f"Campo '{field}' establecido como '{value}'")
            
            # Mostrar progreso
            filled = len(field_values)
            total = len(fields)
            print(f"Progreso: {filled}/{total} campos rellenados")

if __name__ == "__main__":
    main()
