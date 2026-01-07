# 📝 Markdown to DOCX Converter

Утилита для конвертации файлов Markdown в формат Microsoft Word (DOCX) на Windows 11.

## 🎯 Возможности

- ✅ **Графический интерфейс** - удобное GUI приложение
- ✅ **Командная строка** - PowerShell скрипт для автоматизации
- ✅ **Пакетная конвертация** - обработка целых папок
- ✅ **Шаблоны документов** - использование собственных стилей
- ✅ **Умные кавычки** - типографские кавычки
- ✅ **Оглавление** - автоматическая генерация TOC
- ✅ **Нумерация заголовков** - автоматическая нумерация

## 📋 Требования

### Обязательно:
- **Windows 11** (или Windows 10)
- **Python 3.8+** - [Скачать](https://www.python.org/downloads/)
- **Pandoc** - [Скачать](https://pandoc.org/installing.html)

### Проверка установки:

```powershell
# Проверка Python
python --version

# Проверка Pandoc
pandoc --version
```

## 🚀 Установка

### 1. Установка Pandoc

**Способ 1 - Установщик (рекомендуется):**
1. Скачайте установщик: https://github.com/jgm/pandoc/releases/latest
2. Выберите файл `pandoc-X.XX-windows-x86_64.msi`
3. Запустите установщик
4. Перезапустите терминал

**Способ 2 - Через Chocolatey:**
```powershell
choco install pandoc
```

**Способ 3 - Через Winget:**
```powershell
winget install pandoc
```

### 2. Установка Python

Если Python ещё не установлен:
1. Скачайте с https://www.python.org/downloads/
2. При установке **обязательно** отметьте "Add Python to PATH"
3. Перезапустите терминал

### 3. Скачивание утилиты

Разместите файлы в удобной папке:
```
C:\Tools\MarkdownConverter\
├── markdown_converter.py
├── convert.ps1
├── run_gui.bat
└── README.md
```

## 💻 Использование

### Вариант 1: Графический интерфейс (GUI)

**Запуск:**
1. Двойной клик на `run_gui.bat`
   ИЛИ
2. Открыть PowerShell и выполнить:
   ```powershell
   python markdown_converter.py
   ```

**Интерфейс:**
- Выберите входной Markdown файл
- Укажите имя выходного DOCX файла (автоматически предлагается)
- Настройте опции конвертации
- Нажмите "Конвертировать"

**Пакетная конвертация:**
1. Нажмите "Конвертировать папку"
2. Выберите папку с Markdown файлами
3. Все файлы .md и .markdown будут сконвертированы

### Вариант 2: Командная строка (PowerShell)

**Базовое использование:**
```powershell
.\convert.ps1 document.md
```

**С указанием выходного файла:**
```powershell
.\convert.ps1 document.md output.docx
```

**С опциями:**
```powershell
.\convert.ps1 document.md output.docx -SmartQuotes -TOC -NumberSections
```

**С шаблоном:**
```powershell
.\convert.ps1 document.md output.docx -ReferenceDoc "template.docx"
```

**Параметры:**
- `-SmartQuotes` - использовать типографские кавычки
- `-TOC` - добавить оглавление
- `-NumberSections` - нумеровать заголовки
- `-ReferenceDoc` - использовать шаблон документа

### Вариант 3: Прямой вызов Pandoc

```powershell
# Простая конвертация
pandoc document.md -o document.docx

# С опциями (новый синтаксис для Pandoc 3.0+)
pandoc document.md -o document.docx -f markdown+smart --toc --number-sections

# Для старых версий Pandoc (< 3.0)
pandoc document.md -o document.docx --smart --toc --number-sections

# С шаблоном
pandoc document.md -o document.docx --reference-doc=template.docx
```

## 🎨 Использование шаблонов

Шаблоны позволяют применять собственные стили к конвертируемым документам.

**Создание шаблона:**

1. Создайте документ DOCX с нужными стилями в Word
2. Настройте:
   - Шрифты
   - Цвета
   - Заголовки (Heading 1, Heading 2, и т.д.)
   - Колонтитулы
   - Поля страницы

3. Сохраните как `template.docx`

4. Используйте при конвертации:
   ```powershell
   .\convert.ps1 document.md -ReferenceDoc "template.docx"
   ```

**Получение шаблона по умолчанию:**
```powershell
pandoc -o template.docx --print-default-data-file reference.docx
```

## 📖 Примеры Markdown

### Заголовки
```markdown
# Заголовок 1
## Заголовок 2
### Заголовок 3
```

### Списки
```markdown
- Маркированный список
- Элемент 2
  - Вложенный элемент

1. Нумерованный список
2. Элемент 2
```

### Форматирование
```markdown
**Жирный текст**
*Курсив*
***Жирный курсив***
~~Зачёркнутый~~
`Код`
```

### Ссылки и изображения
```markdown
[Текст ссылки](https://example.com)
![Альт текст](image.png)
```

### Таблицы
```markdown
| Заголовок 1 | Заголовок 2 |
|-------------|-------------|
| Ячейка 1    | Ячейка 2    |
| Ячейка 3    | Ячейка 4    |
```

### Блоки кода
````markdown
```python
def hello():
    print("Hello, World!")
```
````

### Цитаты
```markdown
> Это цитата
> Вторая строка цитаты
```

## 🔧 Расширенные возможности Pandoc

### Метаданные в YAML
```markdown
---
title: "Название документа"
author: "Автор"
date: "2025-01-07"
---

# Содержание документа
```

### Оглавление
```powershell
pandoc document.md -o document.docx --toc --toc-depth=3
```

### Нумерация заголовков
```powershell
pandoc document.md -o document.docx --number-sections
```

### Выделение синтаксиса в коде
```powershell
pandoc document.md -o document.docx --highlight-style=tango
```

Доступные стили: `pygments`, `tango`, `espresso`, `zenburn`, `kate`, `monochrome`, `breezedark`, `haddock`

### Фильтры
```powershell
pandoc document.md -o document.docx --filter pandoc-crossref
```

## ⚙️ Настройка

### Изменение шрифта по умолчанию

Создайте файл `.pandoc/reference.docx` и настройте стили в Word.

### Автоматизация через Task Scheduler

Создайте задачу для автоматической конвертации:
```powershell
# Скрипт для мониторинга папки
$watcher = New-Object System.IO.FileSystemWatcher
$watcher.Path = "C:\Documents\Markdown"
$watcher.Filter = "*.md"
$watcher.EnableRaisingEvents = $true

Register-ObjectEvent $watcher "Created" -Action {
    $file = $Event.SourceEventArgs.FullPath
    pandoc $file -o ([System.IO.Path]::ChangeExtension($file, ".docx"))
}
```

## 🐛 Решение проблем

### Pandoc не найден
```powershell
# Проверьте PATH
$env:PATH

# Добавьте Pandoc в PATH вручную
$env:PATH += ";C:\Program Files\Pandoc"

# Или установите постоянно (требуются права администратора)
[Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\Program Files\Pandoc", "Machine")
```

### Python не найден
1. Переустановите Python с опцией "Add to PATH"
2. Или добавьте вручную: `C:\Users\[Username]\AppData\Local\Programs\Python\Python3XX`

### Ошибки кодировки
Убедитесь, что ваш Markdown файл в кодировке UTF-8:
```powershell
# В PowerShell
Get-Content document.md -Encoding UTF8 | Set-Content document.md -Encoding UTF8
```

### Ошибка "--smart has been removed"
Если вы видите ошибку `--smart/-S has been removed`, это значит вы используете новую версию Pandoc (3.0+). Скрипты уже обновлены для работы с новой версией - они используют `-f markdown+smart` вместо устаревшей опции `--smart`.

Если вы используете старую версию Pandoc (< 3.0), замените в скриптах:
```powershell
# Было (новые версии):
-f markdown+smart

# Нужно (старые версии):
--smart
```

### GUI не запускается
```powershell
# Проверьте tkinter
python -m tkinter

# Если не работает, переустановите Python с галочкой "tcl/tk"
```

## 📚 Полезные ссылки

- [Документация Pandoc](https://pandoc.org/MANUAL.html)
- [Markdown Guide](https://www.markdownguide.org/)
- [Pandoc Filters](https://pandoc.org/filters.html)
- [Репозиторий Pandoc на GitHub](https://github.com/jgm/pandoc)

## 🤝 Дополнительные возможности

### Конвертация в другие форматы

```powershell
# В PDF (требуется LaTeX)
pandoc document.md -o document.pdf

# В HTML
pandoc document.md -o document.html

# В ODT (LibreOffice)
pandoc document.md -o document.odt

# В EPUB (электронная книга)
pandoc document.md -o document.epub
```

### Объединение нескольких файлов
```powershell
pandoc chapter1.md chapter2.md chapter3.md -o book.docx
```

### Извлечение медиафайлов
```powershell
pandoc document.md -o document.docx --extract-media=./media
```

## 📝 Лицензия

Этот скрипт распространяется свободно. Используйте как угодно.

Pandoc распространяется под лицензией GPL.

## 💡 Советы

1. **Всегда проверяйте результат** - откройте DOCX в Word и проверьте форматирование
2. **Используйте шаблоны** - для единообразия документов
3. **Версионность** - держите Markdown файлы в Git
4. **Автоматизация** - используйте скрипты для регулярных задач
5. **Резервные копии** - сохраняйте оригиналы Markdown

---

**Версия:** 1.0  
**Дата:** Январь 2025  
**Совместимость:** Windows 11, Windows 10
