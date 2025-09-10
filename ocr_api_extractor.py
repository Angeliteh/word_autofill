"""
Script para extraer texto de PDFs escaneados usando la API de OCR.space.
Utiliza una API key almacenada en el archivo .env para mayor seguridad.
"""
import os
import requests
import json
from dotenv import load_dotenv

class OCRAPIExtractor:
    """
    Clase para extraer texto de documentos usando la API de OCR.space.
    """
    
    def __init__(self):
        """Inicializa el extractor cargando la API key desde .env"""
        # Cargar variables de entorno desde .env
        load_dotenv()
        
        # Obtener la API key
        self.api_key = os.getenv('OCR_API_KEY')
        if not self.api_key:
            raise ValueError("No se encontró OCR_API_KEY en el archivo .env")
        
        # URL base de la API
        self.api_url = "https://api.ocr.space/parse/image"
    
    def extract_text_from_file(self, file_path, language='spa'):
        """
        Extrae texto de un archivo usando la API de OCR.space.
        
        Args:
            file_path (str): Ruta al archivo (PDF, imagen, etc.)
            language (str): Código de idioma ('spa' para español, 'eng' para inglés)
            
        Returns:
            str: Texto extraído del archivo
        """
        print(f"Procesando archivo: {file_path}")
        
        # Verificar que el archivo existe
        if not os.path.exists(file_path):
            print(f"Error: No se encontró el archivo '{file_path}'")
            return ""
        
        try:
            # Preparar los datos para la API
            with open(file_path, 'rb') as file:
                payload = {
                    'apikey': self.api_key,
                    'language': language,
                    'isOverlayRequired': False,
                    'detectOrientation': True,
                    'scale': True,
                    'OCREngine': 2,  # Usar el motor OCR más avanzado
                    'isTable': True  # Mejorar detección de tablas
                }
                
                files = {
                    'file': file
                }
                
                print("Enviando archivo a la API de OCR...")
                response = requests.post(self.api_url, files=files, data=payload, timeout=30)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    if result.get('IsErroredOnProcessing', False):
                        error_msg = result.get('ErrorMessage', 'Error desconocido')
                        print(f"Error en el procesamiento: {error_msg}")
                        return ""
                    
                    # Extraer el texto de la respuesta
                    text = ""
                    if 'ParsedResults' in result and result['ParsedResults']:
                        for parsed_result in result['ParsedResults']:
                            if 'ParsedText' in parsed_result:
                                text += parsed_result['ParsedText'] + "\n"
                    
                    print("Texto extraído exitosamente.")
                    return text.strip()
                else:
                    print(f"Error en la API: {response.status_code} - {response.text}")
                    return ""
                    
        except requests.exceptions.Timeout:
            print("Error: La API tardó demasiado en responder (timeout de 30 segundos)")
            return ""
        except requests.exceptions.ConnectionError:
            print("Error: No se pudo conectar a la API. Verifica tu conexión a internet.")
            return ""
        except requests.exceptions.RequestException as e:
            print(f"Error en la petición HTTP: {str(e)}")
            return ""
        except Exception as e:
            print(f"Error al procesar el archivo: {str(e)}")
            return ""
    
    def extract_and_save(self, input_file, output_file, language='spa'):
        """
        Extrae texto de un archivo y lo guarda en un archivo de texto.
        
        Args:
            input_file (str): Ruta al archivo de entrada
            output_file (str): Ruta al archivo de salida
            language (str): Código de idioma
            
        Returns:
            bool: True si fue exitoso, False en caso contrario
        """
        # Extraer texto
        extracted_text = self.extract_text_from_file(input_file, language)
        
        if not extracted_text:
            print("No se pudo extraer texto del archivo.")
            return False
        
        # Guardar texto en archivo
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"Texto extraído de: {input_file}\n")
                f.write("=" * 50 + "\n\n")
                f.write(extracted_text)
            
            print(f"Texto guardado en: {output_file}")
            return True
            
        except Exception as e:
            print(f"Error al guardar el archivo: {str(e)}")
            return False

def main():
    """Función principal para probar el extractor."""
    try:
        # Crear instancia del extractor
        extractor = OCRAPIExtractor()
        
        # Archivos de entrada y salida
        input_file = "ejemplo_licencia.pdf"
        output_file = "ejemplo_licencia_ocr_api.txt"
        
        # Extraer y guardar texto
        success = extractor.extract_and_save(input_file, output_file, language='spa')
        
        if success:
            print("\nProceso completado exitosamente.")
            print(f"Revisa el archivo '{output_file}' para ver el texto extraído.")
        else:
            print("\nEl proceso falló. Revisa los mensajes de error anteriores.")
            
    except ValueError as e:
        print(f"Error de configuración: {str(e)}")
        print("Asegúrate de que el archivo .env contenga la variable OCR_API_KEY")
    except Exception as e:
        print(f"Error inesperado: {str(e)}")

if __name__ == "__main__":
    main()
