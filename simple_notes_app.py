import tkinter as tk
from tkinter import messagebox, scrolledtext
import json
import os

# Название файла для хранения заметок
NOTES_FILE = "notes.json"

class NotesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 Мой простой менеджер заметок")
        self.root.geometry("600x500")
        self.root.configure(bg='#f0f0f0')

        # Загружаем заметки при старте
        self.notes = self.load_notes()

        # Создаем интерфейс
        self.create_widgets()

    def create_widgets(self):
        # Заголовок
        title_label = tk.Label(
            self.root,
            text="Мои заметки",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#333'
        )
        title_label.pack(pady=10)

        # Поле для ввода заголовка
        tk.Label(self.root, text="Заголовок:", bg='#f0f0f0').pack()
        self.title_entry = tk.Entry(self.root, width=50, font=("Arial", 12))
        self.title_entry.pack(pady=5)

        # Поле для ввода текста заметки (с прокруткой)
        tk.Label(self.root, text="Текст заметки:", bg='#f0f0f0').pack()
        self.text_area = scrolledtext.ScrolledText(
            self.root,
            width=70,
            height=15,
            font=("Arial", 11),
            wrap=tk.WORD
        )
        self.text_area.pack(pady=10, padx=10)

        # Фрейм для кнопок
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=10)

        # Кнопки
        tk.Button(
            button_frame,
            text="💾 Сохранить",
            command=self.save_note,
            bg='#4CAF50',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="🗑️ Удалить все",
            command=self.delete_all_notes,
            bg='#f44336',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="📋 Показать все",
            command=self.show_all_notes,
            bg='#2196F3',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5
        ).pack(side=tk.LEFT, padx=5)

        # Статус бар
        self.status_label = tk.Label(
            self.root,
            text=f"Всего заметок: {len(self.notes)}",
            bg='#e0e0e0',
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

    def load_notes(self):
        """Загружает заметки из файла JSON."""
        if os.path.exists(NOTES_FILE):
            try:
                with open(NOTES_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_notes_to_file(self):
        """Сохраняет заметки в файл JSON."""
        with open(NOTES_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.notes, f, ensure_ascii=False, indent=2)

    def save_note(self):
        """Сохраняет новую заметку."""
        title = self.title_entry.get().strip()
        text = self.text_area.get("1.0", tk.END).strip()

        if not title or not text:
            messagebox.showwarning("Внимание", "Заполните заголовок и текст заметки!")
            return

        # Добавляем заметку
        self.notes.append({"title": title, "text": text})
        self.save_notes_to_file()

        # Очищаем поля
        self.title_entry.delete(0, tk.END)
        self.text_area.delete("1.0", tk.END)

        # Обновляем статус
        self.status_label.config(text=f"Заметка сохранена! Всего заметок: {len(self.notes)}")
        messagebox.showinfo("Успех", "Заметка успешно сохранена!")

    def show_all_notes(self):
        """Показывает все сохранённые заметки в новом окне."""
        if not self.notes:
            messagebox.showinfo("Заметки", "У вас пока нет сохранённых заметок.")
            return

        # Создаем новое окно
        notes_window = tk.Toplevel(self.root)
        notes_window.title("📋 Все мои заметки")
        notes_window.geometry("700x500")

        # Текстовое поле для отображения
        notes_text = scrolledtext.ScrolledText(
            notes_window,
            width=85,
            height=30,
            font=("Courier", 10),
            wrap=tk.WORD
        )
        notes_text.pack(pady=10, padx=10)

        # Формируем текст для отображения
        display_text = ""
        for idx, note in enumerate(self.notes, 1):
            display_text += f"══════ Заметка {idx} ══════\n"
            display_text += f"Заголовок: {note['title']}\n"
            display_text += f"Текст: {note['text']}\n\n"

        notes_text.insert("1.0", display_text)
        notes_text.config(state=tk.DISABLED)  # Только для чтения

    def delete_all_notes(self):
        """Удаляет все заметки."""
        if not self.notes:
            messagebox.showinfo("Удаление", "Нет заметок для удаления.")
            return

        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить ВСЕ заметки?"):
            self.notes = []
            self.save_notes_to_file()
            self.status_label.config(text="Все заметки удалены. Всего заметок: 0")
            messagebox.showinfo("Успех", "Все заметки удалены!")

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = NotesApp(root)
    root.mainloop()