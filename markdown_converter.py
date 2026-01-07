#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown to DOCX Converter - GUI утилита для Windows 11
Использует Pandoc для конвертации Markdown файлов в DOCX
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import subprocess
import os
import sys
from pathlib import Path
import threading

class MarkdownConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown → DOCX Конвертер")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Проверка наличия Pandoc
        self.check_pandoc()
        
        # Настройка стиля
        style = ttk.Style()
        style.theme_use('vista')  # Windows 11 стиль
        
        self.setup_ui()
        
    def check_pandoc(self):
        """Проверяет установлен ли Pandoc"""
        try:
            result = subprocess.run(['pandoc', '--version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            self.pandoc_available = result.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            self.pandoc_available = False
            
    def setup_ui(self):
        """Создает интерфейс приложения"""
        
        # Заголовок
        header_frame = ttk.Frame(self.root, padding="10")
        header_frame.pack(fill=tk.X)
        
        title_label = ttk.Label(header_frame, 
                               text="📝 Конвертер Markdown → DOCX", 
                               font=('Segoe UI', 16, 'bold'))
        title_label.pack()
        
        if not self.pandoc_available:
            warning_label = ttk.Label(header_frame, 
                                     text="⚠️ Pandoc не найден! Установите Pandoc для работы утилиты.",
                                     foreground='red',
                                     font=('Segoe UI', 9))
            warning_label.pack(pady=5)
        
        # Основной контейнер
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Секция выбора файлов
        files_frame = ttk.LabelFrame(main_frame, text="Файлы", padding="10")
        files_frame.pack(fill=tk.X, pady=5)
        
        # Входной файл
        input_frame = ttk.Frame(files_frame)
        input_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(input_frame, text="Markdown файл:").pack(side=tk.LEFT)
        self.input_path = tk.StringVar()
        input_entry = ttk.Entry(input_frame, textvariable=self.input_path, width=50)
        input_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        ttk.Button(input_frame, text="Обзор...", 
                  command=self.browse_input).pack(side=tk.LEFT)
        
        # Выходной файл
        output_frame = ttk.Frame(files_frame)
        output_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(output_frame, text="DOCX файл:").pack(side=tk.LEFT, padx=(0, 10))
        self.output_path = tk.StringVar()
        output_entry = ttk.Entry(output_frame, textvariable=self.output_path, width=50)
        output_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        ttk.Button(output_frame, text="Обзор...", 
                  command=self.browse_output).pack(side=tk.LEFT)
        
        # Опции конвертации
        options_frame = ttk.LabelFrame(main_frame, text="Опции", padding="10")
        options_frame.pack(fill=tk.X, pady=5)
        
        # Reference doc
        ref_frame = ttk.Frame(options_frame)
        ref_frame.pack(fill=tk.X, pady=5)
        
        self.use_reference = tk.BooleanVar()
        ref_check = ttk.Checkbutton(ref_frame, 
                                    text="Использовать шаблон документа:",
                                    variable=self.use_reference,
                                    command=self.toggle_reference)
        ref_check.pack(side=tk.LEFT)
        
        self.reference_path = tk.StringVar()
        self.reference_entry = ttk.Entry(ref_frame, 
                                        textvariable=self.reference_path, 
                                        width=40,
                                        state='disabled')
        self.reference_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.reference_button = ttk.Button(ref_frame, 
                                          text="...", 
                                          command=self.browse_reference,
                                          state='disabled',
                                          width=3)
        self.reference_button.pack(side=tk.LEFT)
        
        # Дополнительные опции
        self.smart_quotes = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, 
                       text="Использовать умные кавычки",
                       variable=self.smart_quotes).pack(anchor=tk.W, pady=2)
        
        self.toc = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_frame, 
                       text="Добавить оглавление",
                       variable=self.toc).pack(anchor=tk.W, pady=2)
        
        self.number_sections = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_frame, 
                       text="Нумеровать заголовки",
                       variable=self.number_sections).pack(anchor=tk.W, pady=2)
        
        # Кнопки действий
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.convert_button = ttk.Button(button_frame, 
                                        text="🔄 Конвертировать", 
                                        command=self.convert,
                                        style='Accent.TButton')
        self.convert_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, 
                  text="📋 Конвертировать папку", 
                  command=self.convert_folder).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, 
                  text="🗑️ Очистить", 
                  command=self.clear_fields).pack(side=tk.LEFT, padx=5)
        
        # Прогресс
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=5)
        
        # Лог
        log_frame = ttk.LabelFrame(main_frame, text="Лог", padding="5")
        log_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, 
                                                 height=10, 
                                                 wrap=tk.WORD,
                                                 font=('Consolas', 9))
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Статус бар
        self.status_var = tk.StringVar(value="Готов")
        status_bar = ttk.Label(self.root, 
                              textvariable=self.status_var, 
                              relief=tk.SUNKEN, 
                              anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def toggle_reference(self):
        """Переключает доступность выбора reference документа"""
        if self.use_reference.get():
            self.reference_entry.config(state='normal')
            self.reference_button.config(state='normal')
        else:
            self.reference_entry.config(state='disabled')
            self.reference_button.config(state='disabled')
            
    def browse_input(self):
        """Открывает диалог выбора входного файла"""
        filename = filedialog.askopenfilename(
            title="Выберите Markdown файл",
            filetypes=[
                ("Markdown файлы", "*.md *.markdown"),
                ("Все файлы", "*.*")
            ]
        )
        if filename:
            self.input_path.set(filename)
            # Автоматически предлагаем имя выходного файла
            if not self.output_path.get():
                base = Path(filename).stem
                directory = Path(filename).parent
                self.output_path.set(str(directory / f"{base}.docx"))
                
    def browse_output(self):
        """Открывает диалог выбора выходного файла"""
        filename = filedialog.asksaveasfilename(
            title="Сохранить как",
            defaultextension=".docx",
            filetypes=[
                ("Word документы", "*.docx"),
                ("Все файлы", "*.*")
            ]
        )
        if filename:
            self.output_path.set(filename)
            
    def browse_reference(self):
        """Открывает диалог выбора reference документа"""
        filename = filedialog.askopenfilename(
            title="Выберите шаблон документа",
            filetypes=[
                ("Word документы", "*.docx"),
                ("Все файлы", "*.*")
            ]
        )
        if filename:
            self.reference_path.set(filename)
            
    def log(self, message):
        """Добавляет сообщение в лог"""
        self.log_text.insert(tk.END, message + '\n')
        self.log_text.see(tk.END)
        self.root.update()
        
    def convert(self):
        """Выполняет конвертацию файла"""
        if not self.pandoc_available:
            messagebox.showerror("Ошибка", 
                               "Pandoc не найден!\n\n"
                               "Установите Pandoc:\n"
                               "https://pandoc.org/installing.html")
            return
            
        input_file = self.input_path.get()
        output_file = self.output_path.get()
        
        if not input_file or not output_file:
            messagebox.showwarning("Внимание", 
                                 "Выберите входной и выходной файлы!")
            return
            
        if not os.path.exists(input_file):
            messagebox.showerror("Ошибка", 
                               f"Файл не найден:\n{input_file}")
            return
            
        # Запускаем конвертацию в отдельном потоке
        thread = threading.Thread(target=self._do_convert, 
                                args=(input_file, output_file))
        thread.daemon = True
        thread.start()
        
    def _do_convert(self, input_file, output_file):
        """Выполняет конвертацию (в отдельном потоке)"""
        self.convert_button.config(state='disabled')
        self.progress.start(10)
        self.status_var.set("Конвертация...")
        
        try:
            # Строим команду Pandoc
            cmd = ['pandoc', input_file, '-o', output_file]
            
            # Добавляем опции
            # В новых версиях Pandoc используем +smart extension вместо --smart
            if self.smart_quotes.get():
                cmd.extend(['-f', 'markdown+smart'])
                
            if self.toc.get():
                cmd.append('--toc')
                
            if self.number_sections.get():
                cmd.append('--number-sections')
                
            if self.use_reference.get() and self.reference_path.get():
                ref_doc = self.reference_path.get()
                if os.path.exists(ref_doc):
                    cmd.extend(['--reference-doc', ref_doc])
            
            self.log(f"Выполняется команда: {' '.join(cmd)}")
            
            # Выполняем конвертацию
            result = subprocess.run(cmd, 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=60,
                                  encoding='utf-8')
            
            if result.returncode == 0:
                self.log("✅ Конвертация успешно завершена!")
                self.status_var.set("Готово")
                messagebox.showinfo("Успех", 
                                  f"Файл успешно сконвертирован:\n{output_file}")
            else:
                error_msg = result.stderr if result.stderr else "Неизвестная ошибка"
                self.log(f"❌ Ошибка конвертации:\n{error_msg}")
                self.status_var.set("Ошибка")
                messagebox.showerror("Ошибка", 
                                   f"Ошибка при конвертации:\n{error_msg}")
                
        except subprocess.TimeoutExpired:
            self.log("❌ Превышено время ожидания!")
            self.status_var.set("Таймаут")
            messagebox.showerror("Ошибка", 
                               "Превышено время ожидания конвертации!")
            
        except Exception as e:
            self.log(f"❌ Исключение: {str(e)}")
            self.status_var.set("Ошибка")
            messagebox.showerror("Ошибка", 
                               f"Произошла ошибка:\n{str(e)}")
            
        finally:
            self.progress.stop()
            self.convert_button.config(state='normal')
            
    def convert_folder(self):
        """Конвертирует все Markdown файлы в папке"""
        if not self.pandoc_available:
            messagebox.showerror("Ошибка", 
                               "Pandoc не найден!")
            return
            
        folder = filedialog.askdirectory(title="Выберите папку с Markdown файлами")
        if not folder:
            return
            
        md_files = list(Path(folder).glob("*.md"))
        md_files.extend(Path(folder).glob("*.markdown"))
        
        if not md_files:
            messagebox.showinfo("Информация", 
                              "В выбранной папке нет Markdown файлов!")
            return
            
        if not messagebox.askyesno("Подтверждение", 
                                   f"Найдено файлов: {len(md_files)}\n"
                                   "Продолжить конвертацию?"):
            return
            
        # Запускаем конвертацию в отдельном потоке
        thread = threading.Thread(target=self._do_batch_convert, 
                                args=(md_files,))
        thread.daemon = True
        thread.start()
        
    def _do_batch_convert(self, md_files):
        """Выполняет пакетную конвертацию"""
        self.convert_button.config(state='disabled')
        self.progress.start(10)
        
        success_count = 0
        fail_count = 0
        
        for md_file in md_files:
            output_file = md_file.with_suffix('.docx')
            self.log(f"\nКонвертация: {md_file.name}...")
            self.status_var.set(f"Конвертация {md_file.name}...")
            
            try:
                cmd = ['pandoc', str(md_file), '-o', str(output_file)]
                
                # В новых версиях Pandoc используем +smart extension
                if self.smart_quotes.get():
                    cmd.extend(['-f', 'markdown+smart'])
                if self.toc.get():
                    cmd.append('--toc')
                if self.number_sections.get():
                    cmd.append('--number-sections')
                if self.use_reference.get() and self.reference_path.get():
                    ref_doc = self.reference_path.get()
                    if os.path.exists(ref_doc):
                        cmd.extend(['--reference-doc', ref_doc])
                
                result = subprocess.run(cmd, 
                                      capture_output=True, 
                                      text=True, 
                                      timeout=60)
                
                if result.returncode == 0:
                    self.log(f"  ✅ {md_file.name} → {output_file.name}")
                    success_count += 1
                else:
                    self.log(f"  ❌ Ошибка: {result.stderr}")
                    fail_count += 1
                    
            except Exception as e:
                self.log(f"  ❌ Исключение: {str(e)}")
                fail_count += 1
                
        self.progress.stop()
        self.convert_button.config(state='normal')
        self.status_var.set("Готово")
        
        self.log(f"\n{'='*50}")
        self.log(f"Завершено: успешно {success_count}, ошибок {fail_count}")
        
        messagebox.showinfo("Завершено", 
                          f"Пакетная конвертация завершена!\n\n"
                          f"Успешно: {success_count}\n"
                          f"Ошибок: {fail_count}")
        
    def clear_fields(self):
        """Очищает все поля"""
        self.input_path.set("")
        self.output_path.set("")
        self.reference_path.set("")
        self.log_text.delete(1.0, tk.END)
        self.status_var.set("Готов")


def main():
    root = tk.Tk()
    app = MarkdownConverterGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
