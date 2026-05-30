import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

class BookTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Tracker")

        # Поля ввода
        tk.Label(root, text="Название книги:").pack()
        self.title_entry = tk.Entry(root)
        self.title_entry.pack()

        tk.Label(root, text="Автор:").pack()
        self.author_entry = tk.Entry(root)
        self.author_entry.pack()

        tk.Label(root, text="Жанр:").pack()
        self.genre_entry = tk.Entry(root)
        self.genre_entry.pack()

        tk.Label(root, text="Количество страниц:").pack()
        self.pages_entry = tk.Entry(root)
        self.pages_entry.pack()

        # Кнопка добавления книги
        self.add_button = tk.Button(root, text="Добавить книгу", command=self.add_book)
        self.add_button.pack()

        # Таблица книг
        self.books_tree = ttk.Treeview(root, columns=("Название", "Автор", "Жанр", "Страницы"), show="headings")
        self.books_tree.heading("Название", text="Название")
        self.books_tree.heading("Автор", text="Автор")
        self.books_tree.heading("Жанр", text="Жанр")
        self.books_tree.heading("Страницы", text="Страницы")
        self.books_tree.pack()

        # Фильтры
        tk.Label(root, text="Фильтр по жанру:").pack()
        self.genre_filter_entry = tk.Entry(root)
        self.genre_filter_entry.pack()

        self.filter_button = tk.Button(root, text="Применить фильтр", command=self.filter_books)
        self.filter_button.pack()

        self.load_books()

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        pages_str = self.pages_entry.get()

        if not title or not author or not genre or not pages_str:
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены.")
            return
        
        try:
            pages = int(pages_str)
        except ValueError:
            messagebox.showerror("Ошибка", "Количество страниц должно быть числом.")
            return
        
        book = {"title": title, "author": author, "genre": genre, "pages": pages}
        self.books_tree.insert("", "end", values=(title, author, genre, pages))
        self.save_books(book)

        # Очистка полей ввода
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.pages_entry.delete(0, tk.END)

    def save_books(self, book):
        if not os.path.exists("books.json"):
            books = []
        else:
            with open("books.json", "r") as file:
                books = json.load(file)
        
        books.append(book)
        with open("books.json", "w") as file:
            json.dump(books, file)

    def load_books(self):
        if os.path.exists("books.json"):
            with open("books.json", "r") as file:
                books = json.load(file)
                for book in books:
                    self.books_tree.insert("", "end", values=(book["title"], book["author"], book["genre"], book["pages"]))

    def filter_books(self):
        genre_filter = self.genre_filter_entry.get()
        for row in self.books_tree.get_children():
            self.books_tree.delete(row)
        
        if os.path.exists("books.json"):
            with open("books.json", "r") as file:
                books = json.load(file)
                for book in books:
                    if genre_filter.lower() in book["genre"].lower():
                        self.books_tree.insert("", "end", values=(book["title"], book["author"], book["genre"], book["pages"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = BookTrackerApp(root)
    root.mainloop()