"""
Script para analizar la plantilla de cuidados maternos y extraer los campos.
"""
from docx import Document
import re

def analizar_plantilla(archivo_plantilla):
    """
    Analiza una plantilla de Word y extrae todos los campos con formato {{CAMPO}}.
    
    Args:
        archivo_plantilla (str): Ruta al archivo de plantilla
        
    Returns:
        list: Lista de campos encontrados
    """
    try:
        # Abrir el documento
        doc = Document(archivo_plantilla)
        
        # Lista para almacenar todos los campos encontrados
        campos_encontrados = set()
        
        # Buscar en párrafos del cuerpo principal
        print("Analizando párrafos del documento...")
        for i, paragraph in enumerate(doc.paragraphs):
            texto = paragraph.text
            if texto.strip():
                print(f"Párrafo {i+1}: {texto[:100]}...")
                # Buscar campos con formato {{CAMPO}}
                campos = re.findall(r'\{\{([^}]+)\}\}', texto)
                campos_encontrados.update(campos)
        
        # Buscar en tablas
        print("\nAnalizando tablas...")
        for i, table in enumerate(doc.tables):
            print(f"Tabla {i+1}:")
            for j, row in enumerate(table.rows):
                for k, cell in enumerate(row.cells):
                    texto = cell.text
                    if texto.strip():
                        print(f"  Celda [{j+1},{k+1}]: {texto[:50]}...")
                        campos = re.findall(r'\{\{([^}]+)\}\}', texto)
                        campos_encontrados.update(campos)
        
        # Buscar en encabezados
        print("\nAnalizando encabezados...")
        for section in doc.sections:
            header = section.header
            for i, paragraph in enumerate(header.paragraphs):
                texto = paragraph.text
                if texto.strip():
                    print(f"Encabezado párrafo {i+1}: {texto[:100]}...")
                    campos = re.findall(r'\{\{([^}]+)\}\}', texto)
                    campos_encontrados.update(campos)
        
        # Buscar en pies de página
        print("\nAnalizando pies de página...")
        for section in doc.sections:
            footer = section.footer
            for i, paragraph in enumerate(footer.paragraphs):
                texto = paragraph.text
                if texto.strip():
                    print(f"Pie de página párrafo {i+1}: {texto[:100]}...")
                    campos = re.findall(r'\{\{([^}]+)\}\}', texto)
                    campos_encontrados.update(campos)
        
        return sorted(list(campos_encontrados))
        
    except Exception as e:
        print(f"Error al analizar la plantilla: {str(e)}")
        return []

def comparar_plantillas():
    """Compara los campos de ambas plantillas."""
    print("=" * 60)
    print("ANÁLISIS DE PLANTILLAS")
    print("=" * 60)
    
    # Analizar plantilla de licencias médicas
    print("\n1. PLANTILLA DE LICENCIAS MÉDICAS:")
    print("-" * 40)
    campos_licencias = analizar_plantilla("CERTIFICACION_DE_LICENCIAS_MEDICAS.docx")
    
    print(f"\nCampos encontrados en licencias médicas ({len(campos_licencias)}):")
    for campo in campos_licencias:
        print(f"  - {campo}")
    
    # Analizar plantilla de cuidados maternos
    print("\n\n2. PLANTILLA DE CUIDADOS MATERNOS:")
    print("-" * 40)
    campos_maternos = analizar_plantilla("CERTIFICACION DE CUIDADOS MATERNOS.docx")
    
    print(f"\nCampos encontrados en cuidados maternos ({len(campos_maternos)}):")
    for campo in campos_maternos:
        print(f"  - {campo}")
    
    # Comparar campos
    print("\n\n3. COMPARACIÓN DE CAMPOS:")
    print("-" * 40)
    
    campos_comunes = set(campos_licencias) & set(campos_maternos)
    campos_solo_licencias = set(campos_licencias) - set(campos_maternos)
    campos_solo_maternos = set(campos_maternos) - set(campos_licencias)
    
    print(f"\nCampos comunes ({len(campos_comunes)}):")
    for campo in sorted(campos_comunes):
        print(f"  ✓ {campo}")
    
    print(f"\nCampos solo en licencias médicas ({len(campos_solo_licencias)}):")
    for campo in sorted(campos_solo_licencias):
        print(f"  📋 {campo}")
    
    print(f"\nCampos solo en cuidados maternos ({len(campos_solo_maternos)}):")
    for campo in sorted(campos_solo_maternos):
        print(f"  🤱 {campo}")
    
    # Recomendaciones
    print("\n\n4. RECOMENDACIONES:")
    print("-" * 40)
    
    porcentaje_comunes = (len(campos_comunes) / max(len(campos_licencias), len(campos_maternos))) * 100
    
    print(f"Similitud entre plantillas: {porcentaje_comunes:.1f}%")
    
    if porcentaje_comunes > 70:
        print("✅ Las plantillas son muy similares. Se recomienda:")
        print("   - Crear una interfaz unificada con campos comunes")
        print("   - Mostrar/ocultar campos específicos según la plantilla seleccionada")
    elif porcentaje_comunes > 40:
        print("⚠️ Las plantillas tienen similitudes moderadas. Se recomienda:")
        print("   - Crear interfaces separadas pero con código compartido")
        print("   - Reutilizar componentes comunes")
    else:
        print("❌ Las plantillas son muy diferentes. Se recomienda:")
        print("   - Crear interfaces completamente separadas")
        print("   - Mantener código base común solo para funcionalidades básicas")

if __name__ == "__main__":
    comparar_plantillas()
