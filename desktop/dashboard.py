
import tkinter as tk
from tkinter import ttk, messagebox

from app import services
from app.database import init_db


class AcademyDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Academy Management System")
        self.root.geometry("1000x650")
        self.root.minsize(850, 550)

        self.selected_student_id = None

        init_db()

        self.setup_style()
        self.create_widgets()
        self.load_students()

    @staticmethod
    def setup_style():
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Segue UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Segue UI", 10, "bold")
        )

    def create_widgets(self):
        header = ttk.Frame(self.root, padding=15)
        header.pack(fill="x")

        ttk.Label(
            header,
            text="Academy Management System",
            font=("Segue UI", 20, "bold")
        ).pack(side="left")

        main = ttk.Frame(self.root, padding=15)
        main.pack(fill="both", expand=True)

        form = ttk.LabelFrame(
            main,
            text="Student Information",
            padding=12
        )
        form.pack(fill="x", pady=(0, 15))

        ttk.Label(form, text="Name").grid(
            row=0, column=0, padx=5, pady=5
        )
        self.name_entry = ttk.Entry(form, width=25)
        self.name_entry.grid(
            row=0, column=1, padx=5, pady=5
        )

        ttk.Label(form, text="Age").grid(
            row=0, column=2, padx=5, pady=5
        )
        self.age_entry = ttk.Entry(form, width=10)
        self.age_entry.grid(
            row=0, column=3, padx=5, pady=5
        )

        ttk.Label(form, text="Phone").grid(
            row=0, column=4, padx=5, pady=5
        )
        self.phone_entry = ttk.Entry(form, width=18)
        self.phone_entry.grid(
            row=0, column=5, padx=5, pady=5
        )

        actions = ttk.Frame(form)
        actions.grid(
            row=1, column=0, columnspan=6, pady=10
        )

        ttk.Button(
            actions,
            text="Add Student",
            command=self.add_student
        ).pack(side="left", padx=5)

        ttk.Button(
            actions,
            text="Update Student",
            command=self.update_student
        ).pack(side="left", padx=5)

        ttk.Button(
            actions,
            text="Delete Student",
            command=self.delete_student
        ).pack(side="left", padx=5)

        ttk.Button(
            actions,
            text="Clear Fields",
            command=self.clear_fields
        ).pack(side="left", padx=5)

        search_frame = ttk.Frame(main)
        search_frame.pack(fill="x", pady=(0, 10))

        ttk.Label(
            search_frame,
            text="Search:"
        ).pack(side="left", padx=5)

        self.search_entry = ttk.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_students
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.load_students
        ).pack(side="left", padx=5)

        table_frame = ttk.Frame(main)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "age", "phone")

        self.student_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.student_table.heading("id", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("age", text="Age")
        self.student_table.heading("phone", text="Phone")

        self.student_table.column(
            "id", width=60, anchor="center"
        )
        self.student_table.column("name", width=250)
        self.student_table.column(
            "age", width=100, anchor="center"
        )
        self.student_table.column("phone", width=180)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.student_table.yview
        )

        self.student_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.student_table.pack(
            side="left", fill="both", expand=True
        )
        scrollbar.pack(side="right", fill="y")

        self.student_table.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    def load_students(self):
        self.refresh_table(services.list_students())

    def refresh_table(self, students):
        for item in self.student_table.get_children():
            self.student_table.delete(item)

        for student in students:
            self.student_table.insert(
                "",
                "end",
                values=(
                    student["id"],
                    student["name"],
                    student["age"],
                    student["phone"] or ""
                )
            )

    def add_student(self):
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        phone = self.phone_entry.get().strip() or None

        if not name or not age:
            messagebox.showwarning(
                "Validation Error",
                "Name and age are required."
            )
            return

        try:
            student = services.create_student({
                "name": name,
                "age": int(age),
                "phone": phone
            })

            messagebox.showinfo(
                "Success",
                f"Student {student['name']} added successfully."
            )

            self.clear_fields()
            self.load_students()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Age must be a valid number."
            )
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def select_student(self, _=None):
        selected = self.student_table.selection()

        if not selected:
            return

        values = self.student_table.item(
            selected[0], "values"
        )

        self.clear_fields()

        self.name_entry.insert(0, values[1])
        self.age_entry.insert(0, values[2])
        self.phone_entry.insert(0, values[3])

        self.selected_student_id = int(values[0])

    def update_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a student first."
            )
            return

        try:
            updated = services.update_student(
                self.selected_student_id,
                {
                    "name": self.name_entry.get().strip(),
                    "age": int(self.age_entry.get().strip()),
                    "phone": self.phone_entry.get().strip() or None
                }
            )

            if updated is None:
                messagebox.showerror(
                    "Error", "Student not found."
                )
                return

            messagebox.showinfo(
                "Success",
                "Student updated successfully."
            )

            self.clear_fields()
            self.load_students()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid age."
            )
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def delete_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a student first."
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this student?"
        )

        if not confirmed:
            return

        try:
            deleted = services.delete_student(
                self.selected_student_id
            )

            if deleted:
                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully."
                )
                self.clear_fields()
                self.load_students()
            else:
                messagebox.showerror(
                    "Error", "Student not found."
                )

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def search_students(self):
        search = self.search_entry.get().strip()
        self.refresh_table(
            services.list_students(search)
        )

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

        self.selected_student_id = None


def run_dashboard():
    root = tk.Tk()
    AcademyDashboard(root)
    root.mainloop()
