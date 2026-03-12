import customtkinter as ctk
from tkinter import messagebox


class Task:
    def __init__(self, title, level, description):
        self.title = title
        self.level = level
        self.description = description

    def __str__(self):
        return f"Title: {self.title}, Level: {self.level}\nDescription: {self.description}"


priority_order = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Urgent": 4
}


def quicksort(tasks):
    if len(tasks) <= 1:
        return tasks

    pivot = tasks[len(tasks) // 2]
    left = [t for t in tasks if priority_order[t.level] > priority_order[pivot.level]]
    middle = [t for t in tasks if priority_order[t.level] == priority_order[pivot.level]]
    right = [t for t in tasks if priority_order[t.level] < priority_order[pivot.level]]

    return quicksort(left) + middle + quicksort(right)


class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("To-Do List Pro")
        self.geometry("1100x700")
        self.minsize(1000, 650)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.tasks = []

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_rowconfigure(10, weight=1)

        self.title_label = ctk.CTkLabel(
            self.sidebar,
            text="Task Manager",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(30, 10))

        self.subtitle_label = ctk.CTkLabel(
            self.sidebar,
            text="Organize your tasks\nin a clean way",
            font=ctk.CTkFont(size=15)
        )
        self.subtitle_label.grid(row=1, column=0, padx=20, pady=(0, 25))

        self.entry_title = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="Task title",
            width=230,
            height=40
        )
        self.entry_title.grid(row=2, column=0, padx=20, pady=10)

        self.level_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Low", "Medium", "High", "Urgent"],
            width=230,
            height=40
        )
        self.level_menu.set("Low")
        self.level_menu.grid(row=3, column=0, padx=20, pady=10)

        self.desc_box = ctk.CTkTextbox(
            self.sidebar,
            width=230,
            height=120
        )
        self.desc_box.grid(row=4, column=0, padx=20, pady=10)

        self.add_button = ctk.CTkButton(
            self.sidebar,
            text="Add Task",
            width=230,
            height=42,
            corner_radius=12,
            command=self.add_task
        )
        self.add_button.grid(row=5, column=0, padx=20, pady=(10, 10))

        self.sort_button = ctk.CTkButton(
            self.sidebar,
            text="Sort by Priority",
            width=230,
            height=42,
            corner_radius=12,
            fg_color="#1f6aa5",
            hover_color="#144870",
            command=self.display_tasks
        )
        self.sort_button.grid(row=6, column=0, padx=20, pady=10)

        self.clear_fields_button = ctk.CTkButton(
            self.sidebar,
            text="Clear Fields",
            width=230,
            height=42,
            corner_radius=12,
            fg_color="#444",
            hover_color="#333",
            command=self.clear_inputs
        )
        self.clear_fields_button.grid(row=7, column=0, padx=20, pady=10)

        self.exit_button = ctk.CTkButton(
            self.sidebar,
            text="Exit",
            width=230,
            height=42,
            corner_radius=12,
            fg_color="#b00020",
            hover_color="#850018",
            command=self.destroy
        )
        self.exit_button.grid(row=8, column=0, padx=20, pady=10)

        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)

        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        self.header_label = ctk.CTkLabel(
            self.main_frame,
            text="Your Tasks",
            font=ctk.CTkFont(size=30, weight="bold")
        )
        self.header_label.grid(row=0, column=0, padx=25, pady=(25, 10), sticky="w")

        self.tasks_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            corner_radius=15
        )
        self.tasks_frame.grid(row=1, column=0, sticky="nsew", padx=25, pady=(0, 25))
        self.tasks_frame.grid_columnconfigure(0, weight=1)

        self.display_tasks()

    def add_task(self):
        title = self.entry_title.get().strip()
        level = self.level_menu.get().strip()
        description = self.desc_box.get("1.0", "end").strip()

        if not title:
            messagebox.showwarning("Warning", "Please enter a task title.")
            return

        if not description:
            messagebox.showwarning("Warning", "Please enter a task description.")
            return

        new_task = Task(title, level, description)
        self.tasks.append(new_task)

        self.clear_inputs()
        self.display_tasks()
        messagebox.showinfo("Success", "Task added successfully.")

    def clear_inputs(self):
        self.entry_title.delete(0, "end")
        self.level_menu.set("Low")
        self.desc_box.delete("1.0", "end")

    def delete_task(self, title):
        found = False

        for i in range(len(self.tasks) - 1, -1, -1):
            if self.tasks[i].title == title:
                self.tasks.pop(i)
                found = True

        if found:
            self.display_tasks()
            messagebox.showinfo("Deleted", f'Task "{title}" was deleted.')
        else:
            messagebox.showwarning("Not found", "You don't have that task in your list.")

    def get_level_color(self, level):
        if level == "Low":
            return "#2ecc71"
        elif level == "Medium":
            return "#f1c40f"
        elif level == "High":
            return "#e67e22"
        elif level == "Urgent":
            return "#e74c3c"
        return "#3498db"

    def display_tasks(self):
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()

        sorted_tasks = quicksort(self.tasks)

        if not sorted_tasks:
            empty_label = ctk.CTkLabel(
                self.tasks_frame,
                text="No tasks available.\nAdd one from the left panel.",
                font=ctk.CTkFont(size=20),
                text_color="gray"
            )
            empty_label.grid(row=0, column=0, padx=20, pady=40)
            return

        for index, task in enumerate(sorted_tasks):
            card = ctk.CTkFrame(self.tasks_frame, corner_radius=18)
            card.grid(row=index, column=0, sticky="ew", padx=10, pady=10)
            card.grid_columnconfigure(0, weight=1)

            top_frame = ctk.CTkFrame(card, fg_color="transparent")
            top_frame.grid(row=0, column=0, sticky="ew", padx=15, pady=(15, 5))
            top_frame.grid_columnconfigure(0, weight=1)

            title_label = ctk.CTkLabel(
                top_frame,
                text=task.title,
                font=ctk.CTkFont(size=22, weight="bold")
            )
            title_label.grid(row=0, column=0, sticky="w")

            level_badge = ctk.CTkLabel(
                top_frame,
                text=task.level,
                fg_color=self.get_level_color(task.level),
                corner_radius=10,
                width=90,
                height=30
            )
            level_badge.grid(row=0, column=1, padx=(10, 0), sticky="e")

            desc_label = ctk.CTkLabel(
                card,
                text=task.description,
                font=ctk.CTkFont(size=15),
                justify="left",
                wraplength=600
            )
            desc_label.grid(row=1, column=0, sticky="w", padx=15, pady=(5, 10))

            delete_button = ctk.CTkButton(
                card,
                text="Delete",
                width=100,
                height=35,
                corner_radius=10,
                fg_color="#b00020",
                hover_color="#850018",
                command=lambda t=task.title: self.delete_task(t)
            )
            delete_button.grid(row=2, column=0, sticky="e", padx=15, pady=(0, 15))


if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()