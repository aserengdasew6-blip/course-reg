import customtkinter as ctk
from tkinter import ttk, messagebox
from PIL import Image
import json
import os


# ---------------- SETTINGS ----------------

DATA_FILE = "students.json"
LOGO_FILE = "images.png"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

students = []
login_success = False


# ---------------- MAIN APPLICATION ----------------

def open_main_window():

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    window = ctk.CTk()
    window.title("Course Registration System")
    window.geometry("1100x700")
    window.minsize(950, 600)

    # ---------------- DATA FUNCTIONS ----------------

    def save_data():
        try:
            with open(DATA_FILE, "w") as file:
                json.dump(students, file, indent=4)
        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save student data:\n{error}"
            )

    def load_data():
        global students

        try:
            with open(DATA_FILE, "r") as file:
                students = json.load(file)

            if not isinstance(students, list):
                students = []

        except FileNotFoundError:
            students = []

        except (json.JSONDecodeError, OSError):
            students = []
            messagebox.showwarning(
                "Data Warning",
                "The saved student file could not be read."
            )

    # ---------------- FORM FUNCTIONS ----------------

    def clear_fields():
        id_entry.delete(0, "end")
        name_entry.delete(0, "end")

        dept_box.set("")
        course_box.set("")
        year_box.set("")
        semester_box.set("")

    def show_in_table(data):

        for item in table.get_children():
            table.delete(item)

        for student in data:
            table.insert("", "end", values=student)

    # ---------------- REGISTER FUNCTION ----------------

    def register():

        student_id = id_entry.get().strip()
        name = name_entry.get().strip()
        department = dept_box.get()
        course = course_box.get()
        year = year_box.get()
        semester = semester_box.get()

        if not all([
            student_id,
            name,
            department,
            course,
            year,
            semester
        ]):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        # Check duplicate student ID and course
        for student in students:
            if student[0] == student_id and student[3] == course:
                messagebox.showwarning(
                    "Duplicate",
                    "This student is already registered for this course."
                )
                return

        new_student = [
            student_id,
            name,
            department,
            course,
            year,
            semester
        ]

        students.append(new_student)

        save_data()
        show_in_table(students)
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

    # ---------------- SELECT ROW FUNCTION ----------------

    def select_row(event):

        selected = table.selection()

        if not selected:
            return

        values = table.item(selected[0], "values")

        if not values:
            return

        clear_fields()

        id_entry.insert(0, values[0])
        name_entry.insert(0, values[1])

        dept_box.set(values[2])
        course_box.set(values[3])
        year_box.set(values[4])
        semester_box.set(values[5])

    # ---------------- UPDATE FUNCTION ----------------

    def update():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a student from the table."
            )
            return

        old_values = list(table.item(selected[0], "values"))

        student_id = id_entry.get().strip()
        name = name_entry.get().strip()
        department = dept_box.get()
        course = course_box.get()
        year = year_box.get()
        semester = semester_box.get()

        if not all([
            student_id,
            name,
            department,
            course,
            year,
            semester
        ]):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        new_student = [
            student_id,
            name,
            department,
            course,
            year,
            semester
        ]

        # Find the original student
        student_index = None

        for i, student in enumerate(students):
            if student == old_values:
                student_index = i
                break

        if student_index is None:
            messagebox.showerror(
                "Error",
                "Student record was not found."
            )
            return

        # Check duplicate ID and course
        for i, student in enumerate(students):

            if i != student_index:
                if student[0] == student_id and student[3] == course:
                    messagebox.showwarning(
                        "Duplicate",
                        "This student is already registered for this course."
                    )
                    return

        students[student_index] = new_student

        save_data()
        show_in_table(students)
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Student information updated successfully!"
        )

    # ---------------- DELETE FUNCTION ----------------

    def delete():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a student to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete the selected student(s)?"
        )

        if not confirm:
            return

        # Get all selected student records
        selected_students = [
            list(table.item(item, "values"))
            for item in selected
        ]

        # Remove selected records
        for selected_student in selected_students:
            if selected_student in students:
                students.remove(selected_student)

        save_data()
        show_in_table(students)
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Selected student(s) deleted successfully!"
        )

    # ---------------- SEARCH FUNCTION ----------------

    def search():

        search_text = search_entry.get().strip().lower()

        if not search_text:
            messagebox.showwarning(
                "Search",
                "Please enter a student ID or name."
            )
            return

        results = []

        for student in students:

            if (
                search_text in student[0].lower()
                or search_text in student[1].lower()
            ):
                results.append(student)

        show_in_table(results)

        if not results:
            messagebox.showinfo(
                "Search",
                "No matching student found."
            )

    # ---------------- SHOW ALL FUNCTION ----------------

    def show_all():

        search_entry.delete(0, "end")
        show_in_table(students)

    # ---------------- DARK MODE FUNCTION ----------------

    def change_appearance():

        if appearance_switch.get() == 1:
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    # ---------------- HEADER ----------------

    header_frame = ctk.CTkFrame(window, height=120)
    header_frame.grid(
        row=0,
        column=0,
        columnspan=2,
        padx=15,
        pady=15,
        sticky="ew"
    )

    header_frame.grid_columnconfigure(0, weight=1)
    header_frame.grid_columnconfigure(1, weight=3)
    header_frame.grid_columnconfigure(2, weight=1)

    # University Logo

    try:
        logo_original = Image.open(LOGO_FILE)

        logo_image = ctk.CTkImage(
            light_image=logo_original,
            dark_image=logo_original,
            size=(90, 90)
        )

        logo_label = ctk.CTkLabel(
            header_frame,
            image=logo_image,
            text=""
        )

        logo_label.grid(
            row=0,
            column=0,
            padx=15,
            pady=10
        )

    except FileNotFoundError:

        logo_label = ctk.CTkLabel(
            header_frame,
            text="UNIVERSITY",
            font=("Arial", 16, "bold")
        )

        logo_label.grid(
            row=0,
            column=0,
            padx=15,
            pady=10
        )

    # Application Title

    title_label = ctk.CTkLabel(
        header_frame,
        text="COURSE REGISTRATION SYSTEM",
        font=("Arial", 24, "bold")
    )

    title_label.grid(
        row=0,
        column=1,
        padx=10,
        pady=20
    )

    # Dark Mode Switch

    appearance_switch = ctk.CTkSwitch(
        header_frame,
        text="Dark Mode",
        command=change_appearance
    )

    appearance_switch.grid(
        row=0,
        column=2,
        padx=15,
        pady=20
    )

    # ---------------- MAIN CONTENT ----------------

    window.grid_columnconfigure(0, weight=0)
    window.grid_columnconfigure(1, weight=1)
    window.grid_rowconfigure(1, weight=1)

    # ---------------- REGISTRATION FORM ----------------

    form_frame = ctk.CTkFrame(window)

    form_frame.grid(
        row=1,
        column=0,
        padx=15,
        pady=10,
        sticky="ns"
    )

    form_title = ctk.CTkLabel(
        form_frame,
        text="Student Registration",
        font=("Arial", 20, "bold")
    )

    form_title.grid(
        row=0,
        column=0,
        columnspan=2,
        padx=15,
        pady=15
    )

    # Student ID

    id_label = ctk.CTkLabel(
        form_frame,
        text="Student ID:"
    )
    id_label.grid(row=1, column=0, padx=10, pady=10)

    id_entry = ctk.CTkEntry(
        form_frame,
        width=200,
        placeholder_text="Enter student ID"
    )
    id_entry.grid(row=1, column=1, padx=10, pady=10)

    # Student Name

    name_label = ctk.CTkLabel(
        form_frame,
        text="Student Name:"
    )
    name_label.grid(row=2, column=0, padx=10, pady=10)

    name_entry = ctk.CTkEntry(
        form_frame,
        width=200,
        placeholder_text="Enter student name"
    )
    name_entry.grid(row=2, column=1, padx=10, pady=10)

    # Department

    dept_label = ctk.CTkLabel(
        form_frame,
        text="Department:"
    )
    dept_label.grid(row=3, column=0, padx=10, pady=10)

    dept_box = ctk.CTkComboBox(
        form_frame,
        width=200,
        state="readonly",
        values=[
            "Computer Science",
            "Information Technology",
            "Software Engineering",
            "Information Systems"
        ]
    )
    dept_box.grid(row=3, column=1, padx=10, pady=10)

    # Course

    course_label = ctk.CTkLabel(
        form_frame,
        text="Course:"
    )
    course_label.grid(row=4, column=0, padx=10, pady=10)

    course_box = ctk.CTkComboBox(
        form_frame,
        width=200,
        state="readonly",
        values=[
            "Programming I",
            "Programming II",
            "Database Systems",
            "Computer Networks",
            "Web Development",
            "Data Structures"
        ]
    )
    course_box.grid(row=4, column=1, padx=10, pady=10)

    # Year

    year_label = ctk.CTkLabel(
        form_frame,
        text="Year:"
    )
    year_label.grid(row=5, column=0, padx=10, pady=10)

    year_box = ctk.CTkComboBox(
        form_frame,
        width=200,
        state="readonly",
        values=[
            "Year 1",
            "Year 2",
            "Year 3",
            "Year 4"
        ]
    )
    year_box.grid(row=5, column=1, padx=10, pady=10)

    # Semester

    semester_label = ctk.CTkLabel(
        form_frame,
        text="Semester:"
    )
    semester_label.grid(row=6, column=0, padx=10, pady=10)

    semester_box = ctk.CTkComboBox(
        form_frame,
        width=200,
        state="readonly",
        values=[
            "Semester 1",
            "Semester 2"
        ]
    )
    semester_box.grid(row=6, column=1, padx=10, pady=10)

    # ---------------- BUTTONS ----------------

    button_frame = ctk.CTkFrame(form_frame)

    button_frame.grid(
        row=7,
        column=0,
        columnspan=2,
        padx=10,
        pady=20
    )

    register_button = ctk.CTkButton(
        button_frame,
        text="Register",
        width=100,
        command=register
    )
    register_button.grid(row=0, column=0, padx=5, pady=5)

    update_button = ctk.CTkButton(
        button_frame,
        text="Update",
        width=100,
        command=update
    )
    update_button.grid(row=0, column=1, padx=5, pady=5)

    delete_button = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=100,
        fg_color="#C0392B",
        hover_color="#922B21",
        command=delete
    )
    delete_button.grid(row=1, column=0, padx=5, pady=5)

    clear_button = ctk.CTkButton(
        button_frame,
        text="Clear",
        width=100,
        fg_color="gray",
        command=clear_fields
    )
    clear_button.grid(row=1, column=1, padx=5, pady=5)

    # Start dropdowns empty
    clear_fields()

    # ---------------- STUDENT TABLE ----------------

    table_frame = ctk.CTkFrame(window)

    table_frame.grid(
        row=1,
        column=1,
        padx=15,
        pady=10,
        sticky="nsew"
    )

    table_frame.grid_columnconfigure(0, weight=1)
    table_frame.grid_rowconfigure(1, weight=1)

    # Search Frame

    search_frame = ctk.CTkFrame(table_frame)

    search_frame.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="ew"
    )

    search_entry = ctk.CTkEntry(
        search_frame,
        width=220,
        placeholder_text="Search by ID or name"
    )
    search_entry.grid(row=0, column=0, padx=10, pady=10)

    search_button = ctk.CTkButton(
        search_frame,
        text="Search",
        width=90,
        command=search
    )
    search_button.grid(row=0, column=1, padx=5, pady=10)

    show_all_button = ctk.CTkButton(
        search_frame,
        text="Show All",
        width=90,
        command=show_all
    )
    show_all_button.grid(row=0, column=2, padx=5, pady=10)

    # Treeview Table

    columns = (
        "ID",
        "Name",
        "Department",
        "Course",
        "Year",
        "Semester"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15,
        selectmode="extended"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=110, anchor="center")

    table.grid(
        row=1,
        column=0,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    # Scrollbar

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    scrollbar.grid(
        row=1,
        column=1,
        sticky="ns",
        pady=10
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.bind(
        "<<TreeviewSelect>>",
        select_row
    )

    # ---------------- LOAD SAVED DATA ----------------

    load_data()
    show_in_table(students)

    # ---------------- CLOSE WINDOW ----------------

    def close_application():
        window.destroy()

    window.protocol(
        "WM_DELETE_WINDOW",
        close_application
    )

    window.mainloop()


# ---------------- ADMIN LOGIN ----------------

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

login_window = ctk.CTk()
login_window.title("Admin Login")
login_window.geometry("400x350")
login_window.resizable(False, False)


def login():

    global login_success

    username = username_entry.get().strip()
    password = password_entry.get()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

        login_success = True
        login_window.destroy()

    else:
        messagebox.showerror(
            "Login Failed",
            "Incorrect username or password."
        )


def close_login():
    login_window.destroy()


login_title = ctk.CTkLabel(
    login_window,
    text="ADMIN LOGIN",
    font=("Arial", 25, "bold")
)
login_title.pack(pady=25)

username_label = ctk.CTkLabel(
    login_window,
    text="Username:"
)
username_label.pack(pady=5)

username_entry = ctk.CTkEntry(
    login_window,
    width=250,
    placeholder_text="Enter username"
)
username_entry.pack(pady=5)

password_label = ctk.CTkLabel(
    login_window,
    text="Password:"
)
password_label.pack(pady=5)

password_entry = ctk.CTkEntry(
    login_window,
    width=250,
    placeholder_text="Enter password",
    show="*"
)
password_entry.pack(pady=5)

login_button = ctk.CTkButton(
    login_window,
    text="Login",
    width=250,
    command=login
)
login_button.pack(pady=25)

login_window.protocol(
    "WM_DELETE_WINDOW",
    close_login
)

login_window.mainloop()


# Open the main application only after successful login

if login_success:
    open_main_window()
