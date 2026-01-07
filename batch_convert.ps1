# Пакетная конвертация Markdown → DOCX
# Использование: .\batch_convert.ps1 [-Folder "путь"] [-Recursive]

param(
    [string]$Folder = ".",
    [switch]$Recursive,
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
    Write-Host "Установите с: https://pandoc.org/installing.html" -ForegroundColor Yellow
    exit 1
}

# Получение списка файлов
if ($Recursive) {
    $mdFiles = Get-ChildItem -Path $Folder -Include *.md,*.markdown -Recurse
} else {
    $mdFiles = Get-ChildItem -Path $Folder -Filter *.md
    $mdFiles += Get-ChildItem -Path $Folder -Filter *.markdown
}

if ($mdFiles.Count -eq 0) {
    Write-Host "Markdown файлы не найдены в: $Folder" -ForegroundColor Yellow
    exit 0
}

Write-Host "╔═══════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   Пакетная конвертация Markdown → DOCX        ║" -ForegroundColor Cyan
Write-Host "╚═══════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""
Write-Host "Найдено файлов: $($mdFiles.Count)" -ForegroundColor White
Write-Host "Папка: $Folder" -ForegroundColor Gray
Write-Host ""

# Подтверждение
$confirm = Read-Host "Продолжить конвертацию? (Y/N)"
if ($confirm -ne "Y" -and $confirm -ne "y") {
    Write-Host "Отменено пользователем." -ForegroundColor Yellow
    exit 0
}

# Формирование базовых аргументов
$baseArgs = @()
# В новых версиях Pandoc используем +smart extension вместо --smart
if ($SmartQuotes) { 
    $baseArgs += @("-f", "markdown+smart") 
}
if ($TOC) { $baseArgs += "--toc" }
if ($NumberSections) { $baseArgs += "--number-sections" }
if ($ReferenceDoc -ne "" -and (Test-Path $ReferenceDoc)) {
    $baseArgs += @("--reference-doc", $ReferenceDoc)
}

Write-Host ""
Write-Host "Начало конвертации..." -ForegroundColor Cyan
Write-Host ("─" * 50)

$successCount = 0
$failCount = 0
$startTime = Get-Date

foreach ($mdFile in $mdFiles) {
    $outputFile = [System.IO.Path]::ChangeExtension($mdFile.FullName, ".docx")
    
    Write-Host "[$($successCount + $failCount + 1)/$($mdFiles.Count)] " -NoNewline -ForegroundColor Gray
    Write-Host "$($mdFile.Name) → " -NoNewline
    
    try {
        $args = @($mdFile.FullName, "-o", $outputFile) + $baseArgs
        
        $result = & pandoc $args 2>&1
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓" -ForegroundColor Green
            $successCount++
        } else {
            Write-Host "✗" -ForegroundColor Red
            Write-Host "  Ошибка: $result" -ForegroundColor Red
            $failCount++
        }
    } catch {
        Write-Host "✗" -ForegroundColor Red
        Write-Host "  Исключение: $_" -ForegroundColor Red
        $failCount++
    }
}

$endTime = Get-Date
$duration = $endTime - $startTime

Write-Host ("─" * 50)
Write-Host ""
Write-Host "╔═══════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║              РЕЗУЛЬТАТЫ                       ║" -ForegroundColor Cyan
Write-Host "╚═══════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""
Write-Host "Всего файлов:    $($mdFiles.Count)" -ForegroundColor White
Write-Host "Успешно:         " -NoNewline -ForegroundColor White
Write-Host "$successCount" -ForegroundColor Green
Write-Host "Ошибок:          " -NoNewline -ForegroundColor White
Write-Host "$failCount" -ForegroundColor $(if ($failCount -gt 0) { "Red" } else { "Gray" })
Write-Host "Время:           $($duration.TotalSeconds.ToString('F2')) сек" -ForegroundColor Gray
Write-Host ""

if ($failCount -eq 0) {
    Write-Host "✓ Все файлы успешно сконвертированы!" -ForegroundColor Green
} else {
    Write-Host "! Конвертация завершена с ошибками." -ForegroundColor Yellow
}
