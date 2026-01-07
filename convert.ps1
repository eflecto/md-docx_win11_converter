# Markdown to DOCX Converter - PowerShell Script
# Использование: .\convert.ps1 input.md [output.docx]

param(
    [Parameter(Mandatory=$true, Position=0)]
    [string]$InputFile,
    
    [Parameter(Position=1)]
    [string]$OutputFile = "",
    
    [switch]$SmartQuotes,
    [switch]$TOC,
    [switch]$NumberSections,
    [string]$ReferenceDoc = ""
)

# Проверка наличия Pandoc
try {
    $null = Get-Command pandoc -ErrorAction Stop
} catch {
    Write-Host "ОШИБКА: Pandoc не найден!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Установите Pandoc с сайта: https://pandoc.org/installing.html" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Для Windows можно скачать установщик или использовать Chocolatey:"
    Write-Host "  choco install pandoc" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}

# Проверка входного файла
if (-not (Test-Path $InputFile)) {
    Write-Host "ОШИБКА: Файл не найден: $InputFile" -ForegroundColor Red
    exit 1
}

# Генерация имени выходного файла если не указано
if ($OutputFile -eq "") {
    $OutputFile = [System.IO.Path]::ChangeExtension($InputFile, ".docx")
}

# Формирование команды Pandoc
$pandocArgs = @($InputFile, "-o", $OutputFile)

# В новых версиях Pandoc используем +smart extension вместо --smart
if ($SmartQuotes) {
    $pandocArgs += @("-f", "markdown+smart")
}

if ($TOC) {
    $pandocArgs += "--toc"
}

if ($NumberSections) {
    $pandocArgs += "--number-sections"
}

if ($ReferenceDoc -ne "" -and (Test-Path $ReferenceDoc)) {
    $pandocArgs += @("--reference-doc", $ReferenceDoc)
}

# Выполнение конвертации
Write-Host "Конвертация: $InputFile → $OutputFile" -ForegroundColor Cyan
Write-Host "Команда: pandoc $($pandocArgs -join ' ')" -ForegroundColor Gray

try {
    & pandoc $pandocArgs
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Конвертация успешно завершена!" -ForegroundColor Green
        Write-Host "Файл сохранён: $OutputFile" -ForegroundColor Green
    } else {
        Write-Host "✗ Ошибка при конвертации (код: $LASTEXITCODE)" -ForegroundColor Red
        exit $LASTEXITCODE
    }
} catch {
    Write-Host "✗ Исключение: $_" -ForegroundColor Red
    exit 1
}
