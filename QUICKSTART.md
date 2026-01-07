# 🚀 Быстрый старт

## Установка (за 3 минуты)

### 1. Проверка окружения
Запустите:
```powershell
.\setup.ps1
```

### 2. Если нужна установка:

**Python:**
- Скачать: https://www.python.org/downloads/
- При установке: ✓ Add Python to PATH

**Pandoc:**
- Скачать: https://github.com/jgm/pandoc/releases/latest
- Файл: `pandoc-X.XX-windows-x86_64.msi`

Или через Chocolatey:
```powershell
choco install pandoc
```

## Использование

### Вариант 1: GUI (Самый простой)
1. Двойной клик на `run_gui.bat`
2. Выберите файл
3. Нажмите "Конвертировать"

### Вариант 2: Командная строка
```powershell
# Простая конвертация
.\convert.ps1 document.md

# С опциями
.\convert.ps1 document.md output.docx -SmartQuotes -TOC

# Пакетная обработка папки
.\batch_convert.ps1 -Folder "C:\Documents\Markdown"
```

### Вариант 3: Прямой Pandoc
```powershell
pandoc document.md -o document.docx
```

## Первый тест

1. Откройте `example.md` в блокноте
2. Конвертируйте:
   ```powershell
   .\convert.ps1 example.md
   ```
3. Откройте `example.docx` в Word

## Опции

- `-SmartQuotes` - умные кавычки („...")
- `-TOC` - оглавление
- `-NumberSections` - нумерация заголовков
- `-ReferenceDoc "template.docx"` - шаблон стилей

## Примеры команд

```powershell
# Базовая конвертация
.\convert.ps1 report.md

# Со всеми опциями
.\convert.ps1 report.md -SmartQuotes -TOC -NumberSections

# С шаблоном
.\convert.ps1 report.md -ReferenceDoc "company_template.docx"

# Конвертировать всю папку
.\batch_convert.ps1 -Folder ".\documents" -SmartQuotes

# Рекурсивно по подпапкам
.\batch_convert.ps1 -Folder ".\projects" -Recursive -TOC
```

## Горячие клавиши (GUI)

- Перетащите `.md` файл в окно для быстрого выбора
- Enter после выбора файла = конвертация

## Советы

1. **Сохраняйте в UTF-8** - избежите проблем с кириллицей
2. **Используйте шаблоны** - для корпоративных стандартов
3. **Проверяйте результат** - первый раз откройте в Word
4. **Git для исходников** - держите Markdown в репозитории

## Проблемы?

```powershell
# Проверка установки
python --version
pandoc --version

# Переустановка с PATH
# Python: ✓ Add Python to PATH при установке
# Pandoc: перезапустите терминал после установки
```

## Полная документация

См. `README.md` для подробных инструкций.

---

**Готово!** Теперь конвертируйте Markdown → DOCX за секунды! 🎉
