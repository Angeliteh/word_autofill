@echo off
echo ========================================
echo   CREANDO EJECUTABLE - CERTIFICACIONES MEDICAS
echo ========================================
echo.

REM Verificar si PyInstaller está instalado
python -c "import PyInstaller" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo PyInstaller no está instalado. Instalando...
    pip install pyinstaller
    echo.
)

REM Crear directorio de distribución si no existe
if not exist "dist" mkdir dist

echo Creando ejecutable...
echo.

REM Crear el ejecutable con PyInstaller
pyinstaller --onefile ^
    --windowed ^
    --name "SistemaCertificacionesMedicas" ^
    --add-data "CERTIFICACION_DE_LICENCIAS_MEDICAS.docx;." ^
    --add-data "CERTIFICACION DE CUIDADOS MATERNOS.docx;." ^
    --add-data ".env;." ^
    --hidden-import "PyQt5" ^
    --hidden-import "python-docx" ^
    --hidden-import "requests" ^
    --hidden-import "python-dotenv" ^
    app_principal.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo   EJECUTABLE CREADO EXITOSAMENTE
    echo ========================================
    echo.
    echo El ejecutable se encuentra en: dist\SistemaCertificacionesMedicas.exe
    echo.
    echo IMPORTANTE: Para distribuir el ejecutable, asegúrate de incluir:
    echo - El archivo .exe generado
    echo - La plantilla: CERTIFICACION_DE_LICENCIAS_MEDICAS.docx
    echo - La plantilla: CERTIFICACION DE CUIDADOS MATERNOS.docx
    echo - El archivo .env con la API key
    echo.
    echo ¿Deseas abrir la carpeta de distribución? (S/N)
    set /p respuesta=
    if /i "%respuesta%"=="S" (
        explorer dist
    )
) else (
    echo.
    echo ========================================
    echo   ERROR AL CREAR EL EJECUTABLE
    echo ========================================
    echo.
    echo Revisa los errores anteriores y verifica que:
    echo - Todos los archivos necesarios estén presentes
    echo - Las dependencias estén instaladas correctamente
    echo.
)

echo.
echo Presiona cualquier tecla para continuar...
pause >nul
