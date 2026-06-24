import tkinter as tk
from tkinter import messagebox
import os

# Save tasks
def save_tasks():
    tasks = task_listbox.get(0, tk.END)

    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Load tasks
def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            for task in file:
                task_listbox.insert(tk.END, task.strip())

    update_count()

# Update task counter
def update_count():
    count_label.config(text=f"Tasks: {task_listbox.size()}")

# Add task
def add_task():
    task = task_entry.get().strip()

    if task:
        priority = priority_var.get()

        task_text = f"[{priority}] {task}"

        task_listbox.insert(tk.END, task_text)

        task_entry.delete(0, tk.END)

        save_tasks()
        update_count()
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Complete task
def complete_task():
    try:
        selected = task_listbox.curselection()[0]

        task = task_listbox.get(selected)

        if not task.startswith("✓ "):
            task_listbox.delete(selected)
            task_listbox.insert(selected, "✓ " + task)

            save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task first!")

# Delete task
def delete_task():
    try:
        selected = task_listbox.curselection()[0]

        task_listbox.delete(selected)

        save_tasks()
        update_count()

    except:
        messagebox.showwarning("Warning", "Select a task first!")

# Clear all tasks
def clear_tasks():
    answer = messagebox.askyesno(
        "Confirm",
        "Delete all tasks?"
    )

    if answer:
        task_listbox.delete(0, tk.END)

        save_tasks()
        update_count()

# Main Window
root = tk.Tk()
root.title("Advanced To-Do List")
root.geometry("550x700")

# Title
title = tk.Label(
    root,
    text="TO-DO LIST",
    font=("Arial", 24, "bold")
)
title.pack(pady=15)

# Task Entry
task_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)
task_entry.pack(pady=10)

# Priority Dropdown
priority_var = tk.StringVar()
priority_var.set("Medium")

priority_menu = tk.OptionMenu(
    root,
    priority_var,
    "High",
    "Medium",
    "Low"
)
priority_menu.pack(pady=5)

# Add Button
add_btn = tk.Button(
    root,
    text="Add Task",
    width=20,
    command=add_task
)
add_btn.pack(pady=10)

# Frame
frame = tk.Frame(root)
frame.pack(pady=10)

# Scrollbar
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Task List
task_listbox = tk.Listbox(
    frame,
    width=50,
    height=15,
    font=("Arial", 12),
    yscrollcommand=scrollbar.set
)
task_listbox.pack(side=tk.LEFT)

scrollbar.config(command=task_listbox.yview)

# Complete Button
complete_btn = tk.Button(
    root,
    text="Mark Complete",
    width=20,
    command=complete_task
)
complete_btn.pack(pady=5)

# Delete Button
delete_btn = tk.Button(
    root,
    text="Delete Task",
    width=20,
    command=delete_task
)
delete_btn.pack(pady=5)

# Clear Button
clear_btn = tk.Button(
    root,
    text="Clear All",
    width=20,
    command=clear_tasks
)
clear_btn.pack(pady=5)

# Counter
count_label = tk.Label(
    root,
    text="Tasks: 0",
    font=("Arial", 12)
)
count_label.pack(pady=10)

# Load tasks
load_tasks()

root.mainloop()