@echo off
REM Запуск Markdown to DOCX Converter (GUI)

echo ========================================
echo  Markdown to DOCX Converter
echo ========================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ОШИБКА: Python не найден!
    echo.
    echo Установите Python с сайта: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM Запуск приложения
echo Запуск приложения...
python markdown_converter.py

if errorlevel 1 (
    echo.
    echo Произошла ошибка при запуске.
    pause
)
