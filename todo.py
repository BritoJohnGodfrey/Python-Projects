import tkinter as tk

# -------------------- Functions --------------------

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task_list.insert(tk.END, line.strip())
    except FileNotFoundError:
        pass


def save_tasks():
    with open("tasks.txt", "w") as file:
        tasks = task_list.get(0, tk.END)
        for task in tasks:
            file.write(task + "\n")


def add_task():
    task = entry.get().strip()

    if task != "":
        task_list.insert(tk.END, task)
        entry.delete(0, tk.END)
        save_tasks()


def delete_task():
    selected = task_list.curselection()

    if selected:
        task_list.delete(selected)
        save_tasks()


# -------------------- Window --------------------

window = tk.Tk()
window.title("To-Do List")
window.geometry("400x500")
window.resizable(False, False)

# -------------------- Title --------------------

title = tk.Label(
    window,
    text="My To-Do List",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# -------------------- Entry --------------------

entry = tk.Entry(
    window,
    width=30,
    font=("Arial", 12)
)
entry.pack(pady=10)

# -------------------- Add Button --------------------

add_button = tk.Button(
    window,
    text="Add Task",
    width=20,
    command=add_task
)
add_button.pack()

# -------------------- Task List --------------------

task_list = tk.Listbox(
    window,
    width=40,
    height=15,
    font=("Arial", 12)
)
task_list.pack(pady=20)

# -------------------- Delete Button --------------------

delete_button = tk.Button(
    window,
    text="Delete Selected Task",
    width=20,
    command=delete_task
)
delete_button.pack()

# -------------------- Load Existing Tasks --------------------

load_tasks()

# -------------------- Run --------------------

window.mainloop()