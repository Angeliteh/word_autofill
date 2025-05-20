import re
import os
import time
from docx import Document

# Importaciones para reconocimiento de voz (comentadas hasta que se instalen)
# import speech_recognition as sr
# import pyttsx3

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
        "NOMBRE": "nombre completo del paciente",
        "DOMICILIO": "dirección completa",
        "RFC": "RFC",
        "EDAD": "edad en años",
        "CATEGORIA": "categoría profesional",
        "ADSCRIPCION": "lugar de adscripción",
        "CCT": "Clave del Centro de Trabajo (CCT)",
        "SISTEMA": "sistema (FEDERAL, ESTATAL, etc.)",
        "SERIE": "número de serie",
        "CARACTER": "carácter (TEMPORAL, PERMANENTE, etc.)",
        "SERVICIO": "tipo de servicio médico",
        "DIAS": "número de días",
        "DEL": "fecha de inicio (formato: DD/MM/AAAA)",
        "AL": "fecha de fin (formato: DD/MM/AAAA)",
        "DIAGNOSTICO": "diagnóstico médico",
        "MEDICO": "nombre del médico",
        "ENTIDAD": "entidad federativa",
        "MUNICIPIO": "municipio"
    }

    return descriptions.get(field, f"valor para {field}")

# Funciones para reconocimiento y síntesis de voz (simuladas por ahora)
def speak(text):
    """
    Convierte texto a voz (simulado por ahora).

    Args:
        text (str): Texto a convertir en voz
    """
    print(f"SISTEMA DICE: {text}")
    # Cuando se implemente con pyttsx3:
    # engine.say(text)
    # engine.runAndWait()

def listen():
    """
    Escucha y reconoce voz (simulado por ahora).

    Returns:
        str: Texto reconocido o None si hubo un error
    """
    # Simulación: usar input en lugar de reconocimiento de voz
    print("🎤 [Escuchando...]")
    text = input("> ").strip()
    print(f"Has dicho: {text}")
    return text

    # Cuando se implemente con speech_recognition:
    # with microphone as source:
    #     recognizer.adjust_for_ambient_noise(source)
    #     print("🎤 [Escuchando...]")
    #     try:
    #         audio = recognizer.listen(source, timeout=5)
    #         text = recognizer.recognize_google(audio, language="es-ES")
    #         print(f"Has dicho: {text}")
    #         return text
    #     except sr.WaitTimeoutError:
    #         speak("No se detectó ninguna voz. Inténtalo de nuevo.")
    #         return None
    #     except sr.UnknownValueError:
    #         speak("No se pudo entender lo que dijiste. Inténtalo de nuevo.")
    #         return None
    #     except sr.RequestError:
    #         speak("No se pudo conectar con el servicio de reconocimiento.")
    #         return None

def guided_voice_fill():
    """
    Guía al usuario con voz para rellenar cada campo de la plantilla.
    """
    # Inicializar reconocimiento y síntesis de voz (comentado hasta que se instalen)
    # global recognizer, microphone, engine
    # recognizer = sr.Recognizer()
    # microphone = sr.Microphone()
    # engine = pyttsx3.init()

    template_path = "plantilla.docx"
    output_path = "output.docx"

    # Verificar que la plantilla existe
    if not os.path.exists(template_path):
        speak(f"Error: No se encontró el archivo de plantilla '{template_path}'")
        return

    # Encontrar campos en la plantilla
    fields = find_template_fields(template_path)

    if not fields:
        speak("No se encontraron campos en la plantilla.")
        speak("Los campos deben tener el formato {{CAMPO}}.")
        return

    speak(f"Bienvenido al sistema de llenado de documentos por voz.")
    speak(f"Se encontraron {len(fields)} campos en la plantilla.")
    speak("Te guiaré paso a paso para rellenar cada campo.")
    speak("Puedes decir 'saltar' para dejar un campo en blanco.")
    speak("Puedes decir 'repetir' para que repita la pregunta.")
    speak("Puedes decir 'salir' en cualquier momento para cancelar.")
    speak("Comencemos.")

    # Diccionario para almacenar los valores de los campos
    field_values = {}

    # Guiar al usuario a través de cada campo
    i = 0
    while i < len(fields):
        field = fields[i]
        description = get_field_description(field)

        speak(f"Por favor, dime el {description}.")

        value = listen()

        if value is None:
            speak("No pude entender. Vamos a intentarlo de nuevo.")
            continue

        if value.lower() == "salir":
            speak("Proceso cancelado.")
            return

        if value.lower() == "repetir":
            continue

        if value.lower() == "saltar":
            speak(f"Campo {field} saltado.")
            i += 1
            continue

        # Confirmar el valor
        speak(f"¿Confirmas '{value}' como {description}? Di 'sí' o 'no'.")
        confirmation = listen()

        if confirmation and confirmation.lower() in ["sí", "si", "s", "yes", "correcto"]:
            field_values[field] = value
            speak(f"Campo {field} establecido como '{value}'")
            i += 1
        else:
            speak("Vamos a intentarlo de nuevo.")

    # Mostrar resumen
    speak("Resumen de los campos rellenados:")
    for field in fields:
        if field in field_values:
            speak(f"{get_field_description(field)}: {field_values[field]}")
        else:
            speak(f"{get_field_description(field)}: en blanco")

    # Confirmar guardado
    speak("¿Desea guardar el documento con estos valores? Di 'sí' o 'no'.")
    confirm = listen()

    if confirm and confirm.lower() in ["sí", "si", "s", "yes"]:
        replace_fields_in_document(template_path, field_values, output_path)
        speak(f"¡Proceso completado! Documento guardado como '{output_path}'")
    else:
        speak("Proceso cancelado. No se ha guardado ningún documento.")

def install_voice_libraries():
    """
    Instrucciones para instalar las bibliotecas necesarias para reconocimiento de voz.
    """
    print("Para habilitar el reconocimiento de voz, necesitas instalar las siguientes bibliotecas:")
    print("1. SpeechRecognition: para reconocimiento de voz")
    print("2. PyAudio: para captura de audio")
    print("3. pyttsx3: para síntesis de voz")
    print("\nPuedes instalarlas con los siguientes comandos:")
    print("pip install SpeechRecognition")
    print("pip install PyAudio")
    print("pip install pyttsx3")
    print("\nUna vez instaladas, descomenta las líneas correspondientes en este archivo.")

    choice = input("\n¿Deseas intentar instalar estas bibliotecas ahora? (s/n): ").strip().lower()
    if choice == 's':
        print("\nInstalando bibliotecas...")
        os.system("pip install SpeechRecognition PyAudio pyttsx3")
        print("\nInstalación completada. Por favor, reinicia el programa.")
    else:
        print("\nPuedes ejecutar el programa en modo simulado sin estas bibliotecas.")

if __name__ == "__main__":
    # Verificar si las bibliotecas de voz están importadas
    try:
        import speech_recognition
        import pyttsx3
        print("Bibliotecas de voz detectadas. Iniciando en modo de voz real.")
        guided_voice_fill()
    except ImportError:
        print("Bibliotecas de voz no detectadas. Iniciando en modo simulado.")
        print("En este modo, deberás escribir las respuestas en lugar de hablar.")
        install_voice_libraries()
        time.sleep(2)
        guided_voice_fill()
