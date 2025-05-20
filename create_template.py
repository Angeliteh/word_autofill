from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_template():
    """
    Crea un documento de plantilla con campos de ejemplo.
    """
    doc = Document()

    # Configurar márgenes
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Título
    title = doc.add_heading('FORMATO DE LICENCIA MÉDICA', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Sección de datos personales
    doc.add_heading('Datos Personales', level=2)
    p = doc.add_paragraph('Nombre: ')
    p.add_run('{{NOMBRE}}').bold = True

    p = doc.add_paragraph('Domicilio: ')
    p.add_run('{{DOMICILIO}}').bold = True

    p = doc.add_paragraph('RFC: ')
    p.add_run('{{RFC}}').bold = True

    p = doc.add_paragraph('Edad: ')
    p.add_run('{{EDAD}}').bold = True

    # Sección de datos profesionales
    doc.add_heading('Datos Profesionales', level=2)
    p = doc.add_paragraph('Categoría: ')
    p.add_run('{{CATEGORIA}}').bold = True

    p = doc.add_paragraph('Adscripción: ')
    p.add_run('{{ADSCRIPCION}}').bold = True

    p = doc.add_paragraph('CCT: ')
    p.add_run('{{CCT}}').bold = True

    p = doc.add_paragraph('Sistema: ')
    p.add_run('{{SISTEMA}}').bold = True

    p = doc.add_paragraph('Serie: ')
    p.add_run('{{SERIE}}').bold = True

    p = doc.add_paragraph('Carácter: ')
    p.add_run('{{CARACTER}}').bold = True

    # Sección de datos médicos
    doc.add_heading('Datos Médicos', level=2)
    p = doc.add_paragraph('Servicio: ')
    p.add_run('{{SERVICIO}}').bold = True

    # Tabla para período de licencia
    doc.add_paragraph('Período de Licencia:')
    table = doc.add_table(rows=2, cols=3)
    table.style = 'Table Grid'

    # Encabezados de tabla
    table.cell(0, 0).text = 'Días'
    table.cell(0, 1).text = 'Del'
    table.cell(0, 2).text = 'Al'

    # Datos de tabla
    table.cell(1, 0).text = '{{DIAS}}'
    table.cell(1, 1).text = '{{DEL}}'
    table.cell(1, 2).text = '{{AL}}'

    # Diagnóstico y médico
    p = doc.add_paragraph('Diagnóstico: ')
    p.add_run('{{DIAGNOSTICO}}').bold = True

    p = doc.add_paragraph('Médico: ')
    p.add_run('{{MEDICO}}').bold = True

    # Ubicación
    doc.add_heading('Ubicación', level=2)
    p = doc.add_paragraph('Entidad: ')
    p.add_run('{{ENTIDAD}}').bold = True

    p = doc.add_paragraph('Municipio: ')
    p.add_run('{{MUNICIPIO}}').bold = True

    # Párrafo final
    doc.add_paragraph()
    p = doc.add_paragraph('Este documento fue generado para ')
    p.add_run('{{NOMBRE}}').bold = True
    p.add_run(' con fecha de expedición del ')
    p.add_run('{{DEL}}').bold = True
    p.add_run(' al ')
    p.add_run('{{AL}}').bold = True
    p.add_run('.')

    # Guardar el documento
    doc.save('plantilla.docx')
    print("Plantilla creada exitosamente como 'plantilla.docx'")

if __name__ == "__main__":
    create_template()
