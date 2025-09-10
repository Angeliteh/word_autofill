"""
Script para probar la API de OCR.space con una imagen simple.
"""
import os
import requests
from dotenv import load_dotenv

def test_ocr_api():
    """Prueba la API de OCR con una URL de imagen simple."""
    # Cargar variables de entorno
    load_dotenv()
    
    # Obtener la API key
    api_key = os.getenv('OCR_API_KEY')
    if not api_key:
        print("Error: No se encontró OCR_API_KEY en el archivo .env")
        return False
    
    print(f"API Key encontrada: {api_key[:10]}...")
    
    # Usar el archivo PDF que ya tenemos
    test_file = "ejemplo_licencia.pdf"

    if not os.path.exists(test_file):
        print(f"Error: No se encontró el archivo {test_file}")
        return False

    try:
        print("Probando conexión con la API de OCR.space...")

        # Parámetros para la API
        payload = {
            'apikey': api_key,
            'language': 'spa',
            'isOverlayRequired': False,
            'OCREngine': 2
        }

        # Enviar archivo
        with open(test_file, 'rb') as file:
            files = {'file': file}
            response = requests.post(
                "https://api.ocr.space/parse/image",
                files=files,
                data=payload,
                timeout=30
            )
        
        print(f"Código de respuesta: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("Respuesta de la API:")
            print(f"- IsErroredOnProcessing: {result.get('IsErroredOnProcessing', 'N/A')}")
            
            if result.get('IsErroredOnProcessing', False):
                print(f"- Error: {result.get('ErrorMessage', 'Error desconocido')}")
                return False
            else:
                if 'ParsedResults' in result and result['ParsedResults']:
                    text = result['ParsedResults'][0].get('ParsedText', '')
                    print(f"- Texto extraído: {text[:100]}...")
                    print("✅ API funcionando correctamente!")
                    return True
                else:
                    print("- No se encontraron resultados")
                    return False
        else:
            print(f"Error HTTP: {response.status_code}")
            print(f"Respuesta: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ Error: Timeout - La API tardó demasiado en responder")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar a la API")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("=== Prueba de API de OCR.space ===")
    success = test_ocr_api()
    
    if success:
        print("\n🎉 La API está funcionando correctamente.")
        print("Ahora puedes usar ocr_api_extractor.py para procesar tu PDF.")
    else:
        print("\n❌ Hay un problema con la API.")
        print("Verifica:")
        print("1. Que tu API key sea válida")
        print("2. Que tengas conexión a internet")
        print("3. Que no hayas excedido el límite de la API gratuita")
