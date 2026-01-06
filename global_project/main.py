from tkinter import *
from tkinter import ttk
import sqlite3
from tkinter import messagebox


class Avtomoyka:
    def __init__(self):
        self.root = Tk()
        self.root.title("Автомойка")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')


        # Инициализация базы данных ПЕРЕД созданием виджетов
        self.login_admin = 'admin'
        self.pass_admin = 'admin'
        self.conn = sqlite3.connect('avtomoyka.db')
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT,
            action TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        self.conn.commit()

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Employees (
                              id INTEGER PRIMARY KEY AUTOINCREMENT,
                              full_name TEXT,
                              phone TEXT,
                              position TEXT,
                              status TEXT DEFAULT 'active',
                              login TEXT,
                              password TEXT,
                              created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            )''')



        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS ApplicationEmployees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application_id INTEGER,
            employee_id INTEGER
        )
        """)


        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Applications (
                              id INTEGER PRIMARY KEY AUTOINCREMENT,
                              client_name TEXT,
                              car_brand TEXT,
                              car_model TEXT,
                              service_category TEXT,
                              details TEXT,
                              price REAL,
                              status TEXT DEFAULT 'active',
                              created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            )''')


        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT,
            phone TEXT,
            position TEXT,
            status TEXT DEFAULT 'active',
            login TEXT,
            password TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')
        self.conn.commit()

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Accounts (
                                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                                  login_name TEXT,
                                  password TEXT  
                                )''')

        # Проверяем, существует ли уже админ
        self.cursor.execute("SELECT * FROM Accounts WHERE login_name=?", (self.login_admin,))
        if not self.cursor.fetchone():
            self.cursor.execute(
                "INSERT INTO Accounts (login_name, password) VALUES (?, ?)",
                (self.login_admin, self.pass_admin)
            )
            self.conn.commit()

        self.create_widgets()
        self.root.mainloop()
        self.conn.close()  # Закрываем соединение при выходе

    def back_to_main(self, parent):
        Button(
            parent,
            text="⬅ Назад в меню",
            font=("Arial", 11),
            bg="#95a5a6",
            fg="white",
            command=self.main_window
        ).pack(pady=10)

    def create_widgets(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        widgets_frame = Frame(self.root, bg='#f0f0f0')
        widgets_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        title = Label(widgets_frame,
                      text="Вход в систему",
                      font=("Arial", 20, "bold"),
                      bg='#f0f0f0',
                      fg='#333')
        title.grid(row=0, column=0, columnspan=2, pady=(0, 30))

        Label(widgets_frame, text="Логин:", font=("Arial", 12),
              bg='#f0f0f0').grid(row=1, column=0, sticky="e", padx=5, pady=5)

        self.login_fild = Entry(widgets_frame, font=("Arial", 12), width=25)
        self.login_fild.grid(row=1, column=1, padx=5, pady=5, ipady=5)
        self.login_fild.insert(0, "admin")  # Для удобства тестирования

        Label(widgets_frame, text="Пароль:", font=("Arial", 12),
              bg='#f0f0f0').grid(row=2, column=0, sticky="e", padx=5, pady=5)

        self.password_fild = Entry(widgets_frame, font=("Arial", 12),
                                   width=25, show="*")
        self.password_fild.grid(row=2, column=1, padx=5, pady=5, ipady=5)
        self.password_fild.insert(0, "admin")  # Для удобства тестирования

        Button(widgets_frame, text="Войти", font=("Arial", 12, "bold"),
               bg='#4CAF50', fg='white', width=15, height=2,
               command=self.proverka_login).grid(row=3, column=0, columnspan=2, pady=20)

    def proverka_login(self):
        login = self.login_fild.get().strip()
        password = self.password_fild.get().strip()

        if not login or not password:
            messagebox.showwarning("Ошибка", "Заполните все поля")
            return

        self.cursor.execute(
            "SELECT * FROM Accounts WHERE login_name=? AND password=?",
            (login, password)
        )
        user = self.cursor.fetchone()

        if not user:
            messagebox.showerror("Ошибка", "Неверный логин или пароль")
            return

        self.current_user = login

        # 👇 определяем роль
        if login == "admin":
            self.user_role = "admin"
        else:
            self.cursor.execute(
                "SELECT position FROM Employees WHERE login = ?",
                (login,)
            )
            row = self.cursor.fetchone()
            self.user_role = row[0] if row else "employee"

        messagebox.showinfo("Успех", f"Вход выполнен как {self.user_role}")
        self.main_window()

    def main_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        main_frame = Frame(self.root, bg='#f0f0f0')
        main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        for i in range(4):
            main_frame.grid_columnconfigure(i, weight=1)

        Label(
            main_frame,
            text=f"Панель управления ({self.user_role})",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0'
        ).grid(row=0, column=0, columnspan=4, pady=20)

        buttons = [
            ("Новая заявка", "#3498db", self.new_application),
            ("Активные заявки", "#2ecc71", self.applications_tabs),
            ("Свободные люди", "#9b59b6", self.free_people),
        ]

        # ❗ Только админ видит эти кнопки
        if self.user_role == "admin":
            buttons.append(("Новый человек", "#e74c3c", self.new_people))
            buttons.append(("Отчёты", "#34495e", self.report_window))

        for i, (text, color, command) in enumerate(buttons):
            Button(
                main_frame,
                text=text,
                font=("Arial", 12),
                bg=color,
                fg='white',
                height=2,
                command=command
            ).grid(row=1, column=i, padx=5, pady=5, sticky="nsew")

        Button(
            main_frame,
            text="Выйти",
            font=("Arial", 12),
            bg='#95a5a6',
            fg='white',
            height=2,
            command=self.create_widgets
        ).grid(row=2, column=0, columnspan=4, pady=20, sticky="ew")


    def two_main_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        # Используем grid для лучшего контроля
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        main_frame = Frame(self.root, bg='#f0f0f0')
        main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        # Настраиваем сетку 4 колонки
        for i in range(4):
            main_frame.grid_columnconfigure(i, weight=1)

        Label(main_frame, text="Панель управления автомойкой",
              font=("Arial", 20, "bold"), bg='#f0f0f0').grid(
            row=0, column=0, columnspan=4, pady=20
        )

        # Кнопки с разными цветами и командами
        buttons = [
            ("Новая заявка", "#3498db", self.new_application),
            ("Активные заявки", "#2ecc71", self.applications_tabs),
            ("Свободные люди", "#9b59b6", self.free_people),
        ]

        for i, (text, color, command) in enumerate(buttons):
            btn = Button(main_frame, text=text, font=("Arial", 12),
                         bg=color, fg='white', height=2,
                         command=command)
            btn.grid(row=1, column=i, padx=5, pady=5, sticky="nsew")

        # Кнопка "Назад" - ИСПРАВЛЕНО!
        Button(main_frame, text="Назад", font=("Arial", 12),
               bg='#95a5a6', fg='white', height=2,
               command=self.create_widgets).grid(
            row=2, column=0, columnspan=4, pady=20, sticky="ew"
        )

    def new_application(self):
        # Очищаем окно
        for widget in self.root.winfo_children():
            widget.destroy()

        # Создаем основной фрейм
        self.main_frame = Frame(self.root, bg='#f0f0f0')
        self.main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # Заголовок
        title = Label(self.main_frame,
                      text="Новая заявка",
                      font=("Arial", 20, "bold"),
                      bg='#f0f0f0')
        title.grid(row=0, column=0, columnspan=2, pady=(0, 30))

        # Текущая строка для grid
        current_row = 1

        # Категория услуги
        Label(self.main_frame,
              text="Что клиент хочет?",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 columnspan=2, pady=10, sticky="w")
        current_row += 1

        self.category = ["Мойка", "Полировка", "Бронеплёнка", "Химчистка"]
        self.category_field = ttk.Combobox(self.main_frame,
                                           values=self.category,
                                           state="readonly",
                                           font=("Arial", 12))
        self.category_field.grid(row=current_row, column=0,
                                 columnspan=2, pady=5, sticky="ew")
        current_row += 1

        # Label для отображения выбранной категории
        self.category_label = Label(self.main_frame,
                                    text="",
                                    font=("Arial", 12, "italic"),
                                    bg='#f0f0f0',
                                    fg='#666')
        self.category_label.grid(row=current_row, column=0,
                                 columnspan=2, pady=5)
        current_row += 1

        # Привязываем событие выбора
        self.category_field.bind("<<ComboboxSelected>>", self.on_category_select)
        self.category_field.current(0)  # Выбираем первый элемент

        # ФИО клиента
        Label(self.main_frame,
              text="ФИО клиента:",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 sticky="w", pady=10)
        self.fio_field = Entry(self.main_frame,
                               font=("Arial", 12),
                               width=30)
        self.fio_field.grid(row=current_row, column=1,
                            pady=10, padx=(10, 0), sticky="w")
        current_row += 1

        # Марка авто
        Label(self.main_frame,
              text="Марка авто:",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 sticky="w", pady=10)
        self.marka_field = Entry(self.main_frame,
                                 font=("Arial", 12),
                                 width=30)
        self.marka_field.grid(row=current_row, column=1,
                              pady=10, padx=(10, 0), sticky="w")
        current_row += 1

        # Модель авто
        Label(self.main_frame,
              text="Модель авто:",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 sticky="w", pady=10)
        self.model_field = Entry(self.main_frame,
                                 font=("Arial", 12),
                                 width=30)
        self.model_field.grid(row=current_row, column=1,
                              pady=10, padx=(10, 0), sticky="w")
        current_row += 1

        # Детали к заказу
        Label(self.main_frame,
              text="Детали к заказу:",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 sticky="nw", pady=10)
        self.detali_field = Text(self.main_frame,
                                 font=("Arial", 12),
                                 width=30,
                                 height=4)
        self.detali_field.grid(row=current_row, column=1,
                               pady=10, padx=(10, 0), sticky="w")
        current_row += 1

        # Стоимость
        Label(self.main_frame,
              text="Стоимость (₽):",
              font=("Arial", 12),
              bg='#f0f0f0').grid(row=current_row, column=0,
                                 sticky="w", pady=10)
        self.price = Entry(self.main_frame,
                           font=("Arial", 12),
                           width=30)
        self.price.grid(row=current_row, column=1,
                        pady=10, padx=(10, 0), sticky="w")
        current_row += 1

        # Кнопки
        button_frame = Frame(self.main_frame, bg='#f0f0f0')
        button_frame.grid(row=current_row, column=0,
                          columnspan=2, pady=30)

        # Кнопка сохранения
        Button(button_frame,
               text="Сохранить заявку",
               font=("Arial", 12, "bold"),
               bg='#4CAF50',
               fg='white',
               padx=20,
               pady=10,
               command=self.save_application).pack(side=LEFT, padx=10)

        # Кнопка отмены
        Button(button_frame,
               text="Отмена",
               font=("Arial", 12),
               bg='#f44336',
               fg='white',
               padx=20,
               pady=10,
               command=self.main_window).pack(side=LEFT, padx=10)

        # ВЫЗЫВАЕМ ТОЛЬКО ПОСЛЕ СОЗДАНИЯ ВСЕХ ВИДЖЕТОВ!
        self.on_category_select(None)  # Теперь self.price уже существует


    def on_category_select(self, event=None):
        """Обработчик выбора категории"""
        selected = self.category_field.get()
        self.category_label.config(text=f"Выбрана категория: {selected}")

        # Автоматически устанавливаем стоимость
        price_map = {
            "Мойка": "500",
            "Полировка": "1200",
            "Бронеплёнка": "8000",
            "Химчистка": "2500"
        }

        if selected in price_map:
            self.price.delete(0, END)
            self.price.insert(0, price_map[selected])

    def save_application(self):
        """Сохранение заявки в базу данных"""
        # Получаем данные из полей
        fio = self.fio_field.get().strip()
        marka = self.marka_field.get().strip()
        model = self.model_field.get().strip()
        category = self.category_field.get()
        details = self.detali_field.get("1.0", END).strip()
        price = self.price.get().strip()

        # Проверяем заполненность обязательных полей
        if not all([fio, marka, model, category, price]):
            messagebox.showwarning("Внимание", "Заполните все обязательные поля!")
            return

        try:
            # Создаем таблицу для заявок, если ее нет


            # Вставляем данные
            self.cursor.execute('''INSERT INTO Applications 
                                  (client_name, car_brand, car_model, 
                                   service_category, details, price)
                                  VALUES (?, ?, ?, ?, ?, ?)''',
                                (fio, marka, model, category, details, float(price)))

            self.conn.commit()

            messagebox.showinfo("Успех", "Заявка успешно сохранена!")

            # Возвращаемся в главное меню
            self.main_window()

        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректную стоимость!")
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка БД", f"Ошибка сохранения: {e}")

    def applications_tabs(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        main_frame = Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        search_frame = Frame(main_frame)
        search_frame.pack(pady=5)

        Label(search_frame, text="Поиск:").pack(side=LEFT)
        search_entry = Entry(search_frame)
        search_entry.pack(side=LEFT, padx=5)

        Button(
            search_frame,
            text="Найти",
            command=lambda: self.search_applications(search_entry.get())
        ).pack(side=LEFT)

        Label(main_frame, text="Заявки",
              font=("Arial", 18, "bold"), bg='#f0f0f0').pack(pady=10)

        filter_frame = Frame(main_frame, bg='#f0f0f0')
        filter_frame.pack(pady=5)

        Button(filter_frame, text="Активные",
               command=lambda: self.show_by_status("active")).pack(side=LEFT, padx=5)

        Button(filter_frame, text="В работе",
               command=lambda: self.show_by_status("in_progress")).pack(side=LEFT, padx=5)

        Button(filter_frame, text="Завершённые",
               command=lambda: self.show_by_status("done")).pack(side=LEFT, padx=5)

        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=BOTH, expand=True)

        tabs = {
            "active": "Активные",
            "in_progress": "В работе",
            "done": "Завершённые"
        }

        for status, title in tabs.items():
            frame = Frame(notebook)
            notebook.add(frame, text=title)
            self.load_applications(frame, status)

        self.back_to_main(main_frame)

    def search_applications(self, query):
        for widget in self.root.winfo_children():
            widget.destroy()

        frame = Frame(self.root)
        frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        Label(frame, text=f"Результаты поиска: {query}",
              font=("Arial", 16, "bold")).pack(pady=10)

        self.cursor.execute("""
            SELECT id, client_name, car_brand, car_model, service_category, price
            FROM Applications
            WHERE client_name LIKE ? OR car_brand LIKE ? OR car_model LIKE ?
        """, (f"%{query}%", f"%{query}%", f"%{query}%"))

        rows = self.cursor.fetchall()
        self.load_applications(frame, "active")
        self.back_to_main(frame)

    def show_by_status(self, status):
        for widget in self.root.winfo_children():
            widget.destroy()

        main_frame = Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        Label(main_frame, text=f"Заявки: {status}",
              font=("Arial", 18, "bold")).pack(pady=10)

        self.load_applications(main_frame, status)

        self.back_to_main(main_frame)

    def load_applications(self, parent, status):

        # 🔥 ОЧИЩАЕМ parent (чтобы не было дублей Treeview)
        for widget in parent.winfo_children():
            widget.destroy()

        tree = ttk.Treeview(
            parent,
            columns=("client", "car", "price"),
            show="tree headings"
        )
        tree.pack(fill=BOTH, expand=True)

        tree.heading("#0", text="Услуга")
        tree.heading("client", text="Клиент")
        tree.heading("car", text="Авто")
        tree.heading("price", text="Цена ₽")

        # 🎨 Цвета по статусу
        tree.tag_configure("active", background="#fffde7")
        tree.tag_configure("in_progress", background="#e3f2fd")
        tree.tag_configure("done", background="#e8f5e9")

        categories = ["Мойка", "Полировка", "Бронеплёнка", "Химчистка"]
        category_nodes = {}

        for cat in categories:
            category_nodes[cat] = tree.insert("", END, text=cat, open=True)

        self.cursor.execute("""
            SELECT id, client_name, car_brand, car_model, service_category, price
            FROM Applications
            WHERE status = ?
        """, (status,))
        rows = self.cursor.fetchall()

        for app_id, client, brand, model, category, price in rows:
            if category in category_nodes:
                tree.insert(
                    category_nodes[category],
                    END,
                    iid=f"app_{app_id}",
                    values=(client, f"{brand} {model}", price),
                    tags=(status,)
                )

        tree.bind("<Double-1>", self.open_application)

    def report_window(self):
        win = Toplevel(self.root)
        win.title("Отчёт")
        win.geometry("320x260")

        Label(win, text="Дата (YYYY-MM-DD):").pack()
        date_entry = Entry(win)
        date_entry.pack()

        Label(win, text="Месяц (YYYY-MM):").pack(pady=5)
        month_entry = Entry(win)
        month_entry.pack()

        def report_day():
            date = date_entry.get()
            self.cursor.execute("""
                SELECT COUNT(*), SUM(price)
                FROM Applications
                WHERE date(created_at) = date(?) AND status='done'
            """, (date,))
            count, total = self.cursor.fetchone()
            show(count, total)

        def report_month():
            month = month_entry.get()
            self.cursor.execute("""
                SELECT COUNT(*), SUM(price)
                FROM Applications
                WHERE strftime('%Y-%m', created_at)=? AND status='done'
            """, (month,))
            count, total = self.cursor.fetchone()
            show(count, total)

        def show(count, total):
            messagebox.showinfo(
                "Отчёт",
                f"Заявок: {count}\n"
                f"Сумма: {total or 0} ₽\n"
                f"Средний чек: {(total / count) if count else 0:.2f} ₽"
            )

        Button(win, text="Отчёт за день", command=report_day).pack(pady=5)
        Button(win, text="Отчёт за месяц", command=report_month).pack(pady=5)

    def open_application(self, event):
        tree = event.widget
        selected = tree.focus()

        if not selected.startswith("app_"):
            return

        app_id = int(selected.replace("app_", ""))

        self.cursor.execute("""
            SELECT client_name, car_brand, car_model,
                   service_category, details, price, status
            FROM Applications
            WHERE id = ?
        """, (app_id,))
        app = self.cursor.fetchone()

        if not app:
            return

        self.show_application_window(app_id, app)

    def show_application_window(self, app_id, app):
        window = Toplevel(self.root)
        window.title(f"Заявка №{app_id}")
        window.geometry("400x450")

        labels = [
            ("Клиент:", app[0]),
            ("Авто:", f"{app[1]} {app[2]}"),
            ("Услуга:", app[3]),
            ("Описание:", app[4]),
            ("Цена:", f"{app[5]} ₽"),
            ("Статус:", app[6])
        ]

        for i, (title, value) in enumerate(labels):
            Label(window, text=title, font=("Arial", 10, "bold")) \
                .grid(row=i, column=0, sticky="w", padx=10, pady=5)
            Label(window, text=value, wraplength=250) \
                .grid(row=i, column=1, sticky="w", padx=10)

        # КНОПКИ — ТОЖЕ grid!
        Button(
            window,
            text="Назначить сотрудника",
            command=lambda: self.assign_employee(app_id)
        ).grid(row=len(labels), column=0, columnspan=2, pady=10)

        Button(
            window,
            text="В работу",
            command=lambda: self.update_status(app_id, "in_progress")
        ).grid(row=len(labels) + 1, column=0, columnspan=2, pady=5)

        Button(
            window,
            text="Завершить",
            command=lambda: self.update_status(app_id, "done")
        ).grid(row=len(labels) + 2, column=0, columnspan=2, pady=5)

    def update_status(self, app_id, status):
        self.cursor.execute(
            "UPDATE Applications SET status = ? WHERE id = ?",
            (status, app_id)
        )
        self.conn.commit()
        messagebox.showinfo("Успех", f"Статус изменён на {status}")
        self.log(f"Изменил статус заявки #{app_id} на {status}")
        self.applications_tabs()

    def assign_employee(self, app_id):
        win = Toplevel(self.root)
        win.title("Назначить сотрудника")
        win.geometry("300x300")

        self.cursor.execute("""
            SELECT id, full_name FROM Employees WHERE status = 'active'
        """)
        employees = self.cursor.fetchall()

        lb = Listbox(win)
        lb.pack(fill=BOTH, expand=True, padx=10, pady=10)

        for emp_id, name in employees:
            lb.insert(END, f"{emp_id}:{name}")

        def save():
            if not lb.curselection():
                return
            emp = lb.get(lb.curselection()[0])
            emp_id = int(emp.split(":")[0])

            self.cursor.execute("""
                INSERT INTO ApplicationEmployees (application_id, employee_id)
                VALUES (?, ?)
            """, (app_id, emp_id))
            self.conn.commit()
            messagebox.showinfo("Успех", "Сотрудник назначен")
            win.destroy()

        Button(win, text="Назначить", command=save).pack(pady=10)

    def free_people(self):
        self.cursor.execute("""
            SELECT full_name, position FROM Employees
            WHERE status = 'active'
        """)
        people = self.cursor.fetchall()

        if not people:
            messagebox.showinfo("Инфо", "Нет свободных сотрудников")
            return

        text = "\n".join([f"{name} — {pos}" for name, pos in people])
        messagebox.showinfo("Свободные сотрудники", text)

    def new_people(self):
        """Простая форма добавления нового сотрудника"""
        for widget in self.root.winfo_children():
            widget.destroy()

        # Создаем фрейм для центрирования
        main_frame = Frame(self.root, bg='#f0f0f0')
        main_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        # Заголовок
        Label(main_frame, text="Новый сотрудник",
              font=("Arial", 16, "bold"), bg='#f0f0f0').grid(
            row=0, column=0, columnspan=2, pady=(0, 20)
        )

        # ФИО
        Label(main_frame, text="ФИО:",
              font=("Arial", 12), bg='#f0f0f0').grid(
            row=1, column=0, sticky="e", pady=5, padx=5
        )
        self.fio_people_entry = Entry(main_frame, font=("Arial", 12), width=25)
        self.fio_people_entry.grid(row=1, column=1, pady=5, padx=5)

        # Номер телефона
        Label(main_frame, text="Телефон:",
              font=("Arial", 12), bg='#f0f0f0').grid(
            row=2, column=0, sticky="e", pady=5, padx=5
        )
        self.number_people_entry = Entry(main_frame, font=("Arial", 12), width=25)
        self.number_people_entry.grid(row=2, column=1, pady=5, padx=5)

        # Должность
        Label(main_frame, text="Должность:",
              font=("Arial", 12), bg='#f0f0f0').grid(
            row=3, column=0, sticky="e", pady=5, padx=5
        )

        self.post_people_combobox = ttk.Combobox(
            main_frame,
            values=["Мойщик", "Администратор", "Полировщик", "Менеджер"],
            state="readonly",
            font=("Arial", 12),
            width=23
        )
        self.post_people_combobox.grid(row=3, column=1, pady=5, padx=5)
        self.post_people_combobox.current(0)

        # Разделитель
        Label(main_frame, text="────── Учетная запись ──────",
              font=("Arial", 10), bg='#f0f0f0', fg='#666').grid(
            row=4, column=0, columnspan=2, pady=10
        )

        # Логин
        Label(main_frame, text="Логин:",
              font=("Arial", 12), bg='#f0f0f0').grid(
            row=5, column=0, sticky="e", pady=5, padx=5
        )
        self.login_people_entry = Entry(main_frame, font=("Arial", 12), width=25)
        self.login_people_entry.grid(row=5, column=1, pady=5, padx=5)

        # Пароль
        Label(main_frame, text="Пароль:",
              font=("Arial", 12), bg='#f0f0f0').grid(
            row=6, column=0, sticky="e", pady=5, padx=5
        )
        self.password_people_entry = Entry(main_frame, font=("Arial", 12), width=25, show="*")
        self.password_people_entry.grid(row=6, column=1, pady=5, padx=5)

        # Кнопки
        Button(main_frame, text="Сохранить", font=("Arial", 12),
               bg='#4CAF50', fg='white', width=12,
               command=self.save_new_person).grid(row=7, column=0, pady=20, padx=5)

        Button(main_frame, text="Отмена", font=("Arial", 12),
               bg='#f44336', fg='white', width=12,
               command=self.main_window).grid(row=7, column=1, pady=20, padx=5)

        def report_window(self):
            win = Toplevel(self.root)
            win.title("Отчёты")
            win.geometry("400x300")

            Label(win, text="Отчёты по завершённым заявкам",
                  font=("Arial", 14, "bold")).pack(pady=10)

            frame = Frame(win)
            frame.pack(pady=10)

            Label(frame, text="Дата (YYYY-MM-DD):").grid(row=0, column=0, sticky="e")
            date_entry = Entry(frame)
            date_entry.grid(row=0, column=1, padx=5)

            Label(frame, text="Месяц (YYYY-MM):").grid(row=1, column=0, sticky="e")
            month_entry = Entry(frame)
            month_entry.grid(row=1, column=1, padx=5)

            result_label = Label(win, text="", font=("Arial", 12))
            result_label.pack(pady=15)

            def show_result(count, total):
                avg = (total / count) if count else 0
                result_label.config(
                    text=(
                        f"Заявок: {count}\n"
                        f"Сумма: {total or 0} ₽\n"
                        f"Средний чек: {avg:.2f} ₽"
                    )
                )

            def report_day():
                date = date_entry.get()
                self.cursor.execute("""
                    SELECT COUNT(*), SUM(price)
                    FROM Applications
                    WHERE date(created_at)=date(?) AND status='done'
                """, (date,))
                show_result(*self.cursor.fetchone())

            def report_month():
                month = month_entry.get()
                self.cursor.execute("""
                    SELECT COUNT(*), SUM(price)
                    FROM Applications
                    WHERE strftime('%Y-%m', created_at)=? AND status='done'
                """, (month,))
                show_result(*self.cursor.fetchone())

            Button(win, text="Отчёт за день", width=20,
                   command=report_day).pack(pady=5)

            Button(win, text="Отчёт за месяц", width=20,
                   command=report_month).pack(pady=5)

    def save_new_person(self):
        """Сохранение нового сотрудника в базу данных"""
        # Получаем данные из полей
        fio = self.fio_people_entry.get().strip()
        phone = self.number_people_entry.get().strip()
        position = self.post_people_combobox.get()
        status = "active"
        login = self.login_people_entry.get().strip()
        password = self.password_people_entry.get().strip()

        if not phone.isdigit() or len(phone) < 10:
            messagebox.showwarning("Ошибка", "Введите корректный номер телефона")
            return

        if not all([fio, phone, position]):
            messagebox.showwarning("Внимание", "Заполните ФИО, телефон и должность!")
            return

        try:
            # Создаем таблицу для сотрудников, если ее нет


            # Проверяем, существует ли уже сотрудник с таким телефоном
            self.cursor.execute("SELECT id FROM Employees WHERE phone = ?", (phone,))
            if self.cursor.fetchone():
                messagebox.showwarning("Внимание", "Сотрудник с таким телефоном уже существует!")
                return

            # Если указаны логин и пароль, проверяем уникальность логина
            if login:
                self.cursor.execute("SELECT id FROM Accounts WHERE login_name = ?", (login,))
                if self.cursor.fetchone():
                    messagebox.showwarning("Внимание", "Пользователь с таким логином уже существует!")
                    return

            # Сохраняем сотрудника
            self.cursor.execute('''INSERT INTO Employees 
                                  (full_name, phone, position, status, login, password)
                                  VALUES (?, ?, ?, ?, ?, ?)''',
                                (fio, phone, position, status, login, password))

            # Если указаны логин и пароль, создаем учетную запись
            if login and password:
                self.cursor.execute('''INSERT INTO Accounts (login_name, password)
                                      VALUES (?, ?)''',
                                    (login, password))

            self.conn.commit()

            messagebox.showinfo("Успех", "Сотрудник успешно добавлен!")

            # Возвращаемся в главное меню
            self.main_window()

        except sqlite3.Error as e:
            messagebox.showerror("Ошибка БД", f"Ошибка сохранения: {e}")

    def log(self, action):
        self.cursor.execute(
            "INSERT INTO Logs (user, action) VALUES (?, ?)",
            (self.current_user, action)
        )
        self.conn.commit()


if __name__ == "__main__":
    app = Avtomoyka()