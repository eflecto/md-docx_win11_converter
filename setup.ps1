# Скрипт установки и проверки окружения
# Markdown to DOCX Converter Setup

Write-Host "╔══════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║  Markdown to DOCX Converter - Проверка окружения     ║" -ForegroundColor Cyan
Write-Host "╚══════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

$allOk = $true

# Проверка Python
Write-Host "[1/2] Проверка Python..." -NoNewline
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python (\d+)\.(\d+)") {
        $major = [int]$Matches[1]
        $minor = [int]$Matches[2]
        
        if ($major -ge 3 -and $minor -ge 8) {
            Write-Host " ✓" -ForegroundColor Green
            Write-Host "  Версия: $pythonVersion" -ForegroundColor Gray
        } else {
            Write-Host " ⚠" -ForegroundColor Yellow
            Write-Host "  Версия: $pythonVersion" -ForegroundColor Yellow
            Write-Host "  Рекомендуется Python 3.8 или выше" -ForegroundColor Yellow
        }
    }
} catch {
    Write-Host " ✗" -ForegroundColor Red
    Write-Host "  Python не найден!" -ForegroundColor Red
    Write-Host "  Установите Python: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "  При установке отметьте 'Add Python to PATH'" -ForegroundColor Yellow
    $allOk = $false
}

Write-Host ""

# Проверка Pandoc
Write-Host "[2/2] Проверка Pandoc..." -NoNewline
try {
    $pandocVersion = pandoc --version 2>&1 | Select-Object -First 1
    Write-Host " ✓" -ForegroundColor Green
    Write-Host "  Версия: $pandocVersion" -ForegroundColor Gray
} catch {
    Write-Host " ✗" -ForegroundColor Red
    Write-Host "  Pandoc не найден!" -ForegroundColor Red
    Write-Host "" 
    Write-Host "  Установите Pandoc одним из способов:" -ForegroundColor Yellow
    Write-Host "" 
    Write-Host "  Способ 1 - Установщик (рекомендуется):" -ForegroundColor Cyan
    Write-Host "    https://github.com/jgm/pandoc/releases/latest" -ForegroundColor White
    Write-Host "    Скачайте файл pandoc-X.XX-windows-x86_64.msi" -ForegroundColor Gray
    Write-Host "" 
    Write-Host "  Способ 2 - Chocolatey:" -ForegroundColor Cyan
    Write-Host "    choco install pandoc" -ForegroundColor White
    Write-Host "" 
    Write-Host "  Способ 3 - Winget:" -ForegroundColor Cyan
    Write-Host "    winget install pandoc" -ForegroundColor White
    Write-Host "" 
    $allOk = $false
}

Write-Host ""
Write-Host ("═" * 54)
Write-Host ""

# Итоги
if ($allOk) {
    Write-Host "✓ Все компоненты установлены!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Готово к использованию:" -ForegroundColor White
    Write-Host "  • GUI приложение: " -NoNewline
    Write-Host "run_gui.bat" -ForegroundColor Cyan
    Write-Host "  • Командная строка: " -NoNewline
    Write-Host ".\convert.ps1 file.md" -ForegroundColor Cyan
    Write-Host "  • Пакетная обработка: " -NoNewline
    Write-Host ".\batch_convert.ps1 -Folder ." -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Документация: README.md" -ForegroundColor Gray
} else {
    Write-Host "⚠ Требуется установка недостающих компонентов" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "После установки запустите этот скрипт снова." -ForegroundColor Gray
}

Write-Host ""
Write-Host "Нажмите любую клавишу для выхода..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
