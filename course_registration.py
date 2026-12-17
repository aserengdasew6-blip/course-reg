# Course Registration System
# Made with Python and CustomTkinter

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

# This list keeps all the registered students
# Each student is a list like: [id, name, department, course, year, semester]
students = []


# ---------------- FUNCTIONS ----------------

def clear_fields():
    id_entry.delete(0, "end")
    name_entry.delete(0, "end")
    dept_box.set("")
    course_box.set("")
    year_box.set("")
    semester_box.set("")


def show_in_table(data):
    # first remove old rows from the table
    for row in table.get_children():
        table.delete(row)
    # then add the new rows
    for student in data:
        table.insert("", "end", values=student)


def register():
    student_id = id_entry.get().strip()
    name = name_entry.get().strip()
    dept = dept_box.get()
    course = course_box.get()
    year = year_box.get()
    semester = semester_box.get()

    # check if any field is empty
    if student_id == "" or name == "" or dept == "" or course == "" or year == "" or semester == "":
        messagebox.showerror("Error", "Please fill all the fields!")
        return

    # check for duplicate (same student in the same course)
    for student in students:
        if student[0] == student_id and student[3] == course:
            messagebox.showerror("Error", "This student is already registered for this course!")
            return

    students.append([student_id, name, dept, course, year, semester])
    show_in_table(students)
    clear_fields()
    messagebox.showinfo("Success", "Student registered successfully!")


def select_row(event):
    # when you click a row, put its data in the fields
    selected = table.focus()
    if selected == "":
        return
    values = table.item(selected, "values")
    clear_fields()
    id_entry.insert(0, values[0])
    name_entry.insert(0, values[1])
    dept_box.set(values[2])
    course_box.set(values[3])
    year_box.set(values[4])
    semester_box.set(values[5])


def update():
    selected = table.focus()
    if selected == "":
        messagebox.showwarning("Warning", "Please select a record to update!")
        return

    student_id = id_entry.get().strip()
    name = name_entry.get().strip()
    dept = dept_box.get()
    course = course_box.get()
    year = year_box.get()
    semester = semester_box.get()

    if student_id == "" or name == "" or dept == "" or course == "" or year == "" or semester == "":
        messagebox.showerror("Error", "Please fill all the fields!")
        return

    old_values = list(table.item(selected, "values"))

    # make sure the update does not make a duplicate
    for student in students:
        if student != old_values and student[0] == student_id and student[3] == course:
            messagebox.showerror("Error", "This student is already registered for this course!")
            return

    index = students.index(old_values)
    students[index] = [student_id, name, dept, course, year, semester]
    show_in_table(students)
    clear_fields()
    messagebox.showinfo("Success", "Record updated successfully!")


def delete():
    selected_rows = table.selection()
    if len(selected_rows) == 0:
        messagebox.showwarning("Warning", "Please select a record to delete!")
        return

    # ask before deleting
    if len(selected_rows) == 1:
        answer = messagebox.askyesno("Confirm", "Are you sure you want to delete this record?")
    else:
        answer = messagebox.askyesno("Confirm", "Are you sure you want to delete " + str(len(selected_rows)) + " records?")

    if answer:
        for row in selected_rows:
            values = list(table.item(row, "values"))
            students.remove(values)
        show_in_table(students)
        clear_fields()
        messagebox.showinfo("Deleted", "Record deleted successfully!")


def search():
    word = search_entry.get().strip().lower()
    if word == "":
        messagebox.showwarning("Warning", "Please type something to search!")
        return

    results = []
    for student in students:
        # search by student id or name
        if word in student[0].lower() or word in student[1].lower():
            results.append(student)

    if len(results) == 0:
        messagebox.showinfo("Not Found", "No matching record was found.")
    else:
        show_in_table(results)


def show_all():
    search_entry.delete(0, "end")
    show_in_table(students)


# ---------------- WINDOW ----------------

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("Course Registration System")
window.geometry("950x600")

title = ctk.CTkLabel(window, text="Course Registration System", font=("Arial", 26, "bold"))
title.grid(row=0, column=0, columnspan=2, pady=15)

# ---------------- FORM FRAME (left side) ----------------

form_frame = ctk.CTkFrame(window)
form_frame.grid(row=1, column=0, padx=15, pady=10, sticky="n")

ctk.CTkLabel(form_frame, text="Student ID:").grid(row=0, column=0, padx=10, pady=8, sticky="w")
id_entry = ctk.CTkEntry(form_frame, width=200)
id_entry.grid(row=0, column=1, padx=10, pady=8)

ctk.CTkLabel(form_frame, text="Full Name:").grid(row=1, column=0, padx=10, pady=8, sticky="w")
name_entry = ctk.CTkEntry(form_frame, width=200)
name_entry.grid(row=1, column=1, padx=10, pady=8)

ctk.CTkLabel(form_frame, text="Department:").grid(row=2, column=0, padx=10, pady=8, sticky="w")
dept_box = ctk.CTkComboBox(form_frame, width=200, state="readonly",
                           values=["Computer Science", "Information Technology", "Software Engineering", "Information Systems"])
dept_box.grid(row=2, column=1, padx=10, pady=8)

ctk.CTkLabel(form_frame, text="Course:").grid(row=3, column=0, padx=10, pady=8, sticky="w")
course_box = ctk.CTkComboBox(form_frame, width=200, state="readonly",
                             values=["Programming I", "Programming II", "Database Systems",
                                     "Computer Networks", "Web Development", "Data Structures"])
course_box.grid(row=3, column=1, padx=10, pady=8)

ctk.CTkLabel(form_frame, text="Year:").grid(row=4, column=0, padx=10, pady=8, sticky="w")
year_box = ctk.CTkComboBox(form_frame, width=200, state="readonly",
                           values=["Year 1", "Year 2", "Year 3", "Year 4"])
year_box.grid(row=4, column=1, padx=10, pady=8)

ctk.CTkLabel(form_frame, text="Semester:").grid(row=5, column=0, padx=10, pady=8, sticky="w")
semester_box = ctk.CTkComboBox(form_frame, width=200, state="readonly",
                               values=["Semester 1", "Semester 2"])
semester_box.grid(row=5, column=1, padx=10, pady=8)

# make the comboboxes start empty
clear_fields()

# ---------------- BUTTON FRAME ----------------

button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
button_frame.grid(row=6, column=0, columnspan=2, pady=15)

ctk.CTkButton(button_frame, text="Register", width=100, command=register).grid(row=0, column=0, padx=5, pady=5)
ctk.CTkButton(button_frame, text="Update", width=100, command=update).grid(row=0, column=1, padx=5, pady=5)
ctk.CTkButton(button_frame, text="Delete", width=100, fg_color="red", command=delete).grid(row=1, column=0, padx=5, pady=5)
ctk.CTkButton(button_frame, text="Clear", width=100, fg_color="gray", command=clear_fields).grid(row=1, column=1, padx=5, pady=5)

# ---------------- TABLE FRAME (right side) ----------------

table_frame = ctk.CTkFrame(window)
table_frame.grid(row=1, column=1, padx=15, pady=10, sticky="n")

# search bar
search_entry = ctk.CTkEntry(table_frame, width=250, placeholder_text="Search by ID or Name")
search_entry.grid(row=0, column=0, padx=10, pady=10)
ctk.CTkButton(table_frame, text="Search", width=80, command=search).grid(row=0, column=1, padx=5, pady=10)
ctk.CTkButton(table_frame, text="Show All", width=80, command=show_all).grid(row=0, column=2, padx=5, pady=10)

# the table (Treeview)
columns = ("ID", "Name", "Department", "Course", "Year", "Semester")
table = ttk.Treeview(table_frame, columns=columns, show="headings", height=15, selectmode="extended")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=90)

table.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

# when a row is clicked, call select_row
table.bind("<<TreeviewSelect>>", select_row)

window.mainloop()
