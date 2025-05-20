import re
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

    # Imprimir contenido de párrafos para depuración
    print("Contenido de párrafos:")
    for i, para in enumerate(doc.paragraphs):
        print(f"Párrafo {i}: {para.text}")
        matches = re.findall(pattern, para.text)
        for match in matches:
            fields.add(match)

    # Imprimir contenido de tablas para depuración
    print("\nContenido de tablas:")
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                for p_idx, para in enumerate(cell.paragraphs):
                    print(f"Tabla {t_idx}, Fila {r_idx}, Celda {c_idx}, Párrafo {p_idx}: {para.text}")
                    matches = re.findall(pattern, para.text)
                    for match in matches:
                        fields.add(match)

    return sorted(list(fields))

if __name__ == "__main__":
    template_path = "plantilla.docx"
    fields = find_template_fields(template_path)

    print("\nCampos encontrados en la plantilla:")
    for field in fields:
        print(f"- {{{{{field}}}}}")
