import tkinter as tk
from tkinter import messagebox
import database

# create database table
database.create_table()

def add_record():
    database.add_patient(
        name_entry.get(),
        age_entry.get(),
        gender_entry.get(),
        blood_entry.get(),
        history_entry.get(),
        allergy_entry.get()
    )
    messagebox.showinfo("Success", "Patient record added")
    clear_fields()
    view_records()

def view_records():
    records_list.delete(0, tk.END)
    for row in database.fetch_patients():
        records_list.insert(tk.END, row)

def clear_fields():
    for entry in entries:
        entry.delete(0, tk.END)

root = tk.Tk()
root.title("Basic PHR System")
root.geometry("700x500")

labels = ["Name", "Age", "Gender", "Blood Group", "Medical History", "Allergies"]
entries = []

for i, label in enumerate(labels):
    tk.Label(root, text=label).grid(row=i, column=0, padx=10, pady=5)
    entry = tk.Entry(root, width=40)
    entry.grid(row=i, column=1)
    entries.append(entry)

name_entry, age_entry, gender_entry, blood_entry, history_entry, allergy_entry = entries

tk.Button(root, text="Add Record", command=add_record).grid(row=6, column=1, pady=10)
tk.Button(root, text="View Records", command=view_records).grid(row=7, column=1)

records_list = tk.Listbox(root, width=100)
records_list.grid(row=8, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()
