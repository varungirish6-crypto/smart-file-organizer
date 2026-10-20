import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

FILE_TYPES = {
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif", ".webp", ".svg", ".ico"
    },
    "Documents": {
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".pages", ".md"
    },
    "Spreadsheets": {
        ".xls", ".xlsx", ".csv", ".ods", ".numbers"
    },
    "Presentations": {
        ".ppt", ".pptx", ".odp", ".key"
    },
    "Videos": {
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".mpeg", ".mpg", ".3gp", ".m4v"
    },
    "Music": {
        ".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma", ".aiff", ".mid", ".midi"
    },
    "Archives": {
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"
    },
    "Code": {
        ".py", ".pyw", ".ipynb", ".java", ".c", ".cpp", ".cc", ".h", ".hpp", ".js", ".ts", ".html", ".css", ".php", ".sh", ".bat", ".cmd"
    },
    "Data": {
        ".json", ".xml", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".sql", ".db", ".sqlite", ".sqlite3"
    },
    "Applications": {
        ".exe", ".msi", ".apk", ".dmg", ".pkg", ".deb", ".rpm", ".app", ".jar"
    },
}

EXTENSION_TO_CATEGORY = {
    extension: category
    for category, extensions in FILE_TYPES.items()
    for extension in extensions
}


def get_category(extension: str) -> str:
    """Return category name for a file extension, defaulting to Others."""
    return EXTENSION_TO_CATEGORY.get(extension.lower(), "Others")


def make_unique_path(path: str) -> str:
    """Return a non-existing file path by adding an incrementing suffix if needed."""
    if not os.path.exists(path):
        return path

    base, extension = os.path.splitext(path)
    counter = 1

    while True:
        candidate = f"{base} ({counter}){extension}"
        if not os.path.exists(candidate):
            return candidate
        counter += 1


class FileOrganizerApp:
    def __init__(self, window: ctk.CTk) -> None:
        self.window = window
        self.selected_folders: list[str] = []
        self.operation_history: list[list[dict[str, str]]] = []

        self.window.title("Smart File Organizer")
        self.window.geometry("560x420")
        self._build_ui()

    def _build_ui(self) -> None:
        title = ctk.CTkLabel(self.window, text="Smart File Organizer", font=("Arial", 20))
        title.pack(pady=15)

        instructions = ctk.CTkLabel(
            self.window,
            text="Add folders, then click 'Organize All' to sort files by type.",
            font=("Arial", 10),
            wraplength=500,
            justify="center",
        )
        instructions.pack(pady=5)

        button_frame = ctk.CTkFrame(self.window)
        button_frame.pack(pady=10)

        add_button = ctk.CTkButton(button_frame, text="➕ Add Folder(s)", command=self.select_folders)
        add_button.grid(row=0, column=0, padx=5)

        remove_button = ctk.CTkButton(button_frame, text="➖ Remove Selected", command=self.remove_selected_folder)
        remove_button.grid(row=0, column=1, padx=5)

        organize_button = ctk.CTkButton(
            button_frame,
            text="✨ Organize All",
            command=self.organize_all,
            fg_color="#4CAF50",
            text_color="white",
        )
        organize_button.grid(row=0, column=2, padx=5)

        undo_button = ctk.CTkButton(button_frame, text="↩ Undo", command=self.undo_last_operation)
        undo_button.grid(row=0, column=3, padx=5)

        self.count_label = ctk.CTkLabel(self.window, text="0 folder(s) selected", font=("Arial", 10))
        self.count_label.pack(pady=5)

        self.progress = ctk.CTkProgressBar(self.window, width=400)
        self.progress.pack(pady=5)
        self.progress.set(0)

        list_frame = ctk.CTkFrame(self.window)
        list_frame.pack(fill="both", expand=True, padx=20, pady=10)

        scrollbar = ctk.CTkScrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.folder_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Arial", 10),
            height=10,
            bg="#2b2b2b",
            fg="white",
            selectbackground="#1f6aa5",
            selectforeground="white",
            borderwidth=0,
            highlightthickness=0,
        )
        self.folder_listbox.pack(side="left", fill="both", expand=True)

        scrollbar.configure(command=self.folder_listbox.yview)

    def refresh_folder_list(self) -> None:
        self.folder_listbox.delete(0, tk.END)
        for folder in self.selected_folders:
            self.folder_listbox.insert(tk.END, folder)
        self.count_label.configure(text=f"{len(self.selected_folders)} folder(s) selected")

    def select_folders(self) -> None:
        """Allow selecting one or more folders by repeating directory selection."""
        added_count = 0

        while True:
            selected = filedialog.askdirectory(title="Select folder to add")
            if not selected:
                break

            normalized = os.path.normpath(selected)
            if normalized not in self.selected_folders:
                self.selected_folders.append(normalized)
                added_count += 1

            add_another = messagebox.askyesno("Add more", "Add another folder?")
            if not add_another:
                break

        if added_count:
            self.refresh_folder_list()

    def remove_selected_folder(self) -> None:
        selection = self.folder_listbox.curselection()
        if not selection:
            messagebox.showwarning("Nothing selected", "Select a folder to remove first.")
            return

        index = selection[0]
        self.selected_folders.pop(index)
        self.refresh_folder_list()

    def move_with_collision_handling(self, source_path: str, destination_path: str) -> str:
        os.makedirs(os.path.dirname(destination_path), exist_ok=True)
        safe_destination = make_unique_path(destination_path)
        shutil.move(source_path, safe_destination)
        return safe_destination

    def organize_folder(self, folder_path: str) -> list[dict[str, str]]:
        """Organize files in a single folder and return move records for undo."""
        moves: list[dict[str, str]] = []

        for filename in os.listdir(folder_path):
            source_path = os.path.join(folder_path, filename)

            if not os.path.isfile(source_path) or filename.startswith("."):
                continue

            extension = os.path.splitext(filename)[1].lower()
            category = get_category(extension)
            destination_dir = os.path.join(folder_path, category)
            destination_path = os.path.join(destination_dir, filename)

            final_destination = self.move_with_collision_handling(source_path, destination_path)
            moves.append({"from": source_path, "to": final_destination})

        return moves

    def organize_all(self) -> None:
        if not self.selected_folders:
            messagebox.showwarning("No folders", "Please add at least one folder first.")
            return

        total_moved = 0
        all_moves: list[dict[str, str]] = []
        per_folder_summary: list[str] = []

        self.progress.set(0)
        self.window.update_idletasks()

        for index, folder in enumerate(self.selected_folders, start=1):
            try:
                folder_moves = self.organize_folder(folder)
                moved_count = len(folder_moves)
                total_moved += moved_count
                all_moves.extend(folder_moves)
                per_folder_summary.append(f"• {folder}: {moved_count} file(s) moved")
            except Exception as error:
                per_folder_summary.append(f"• {folder}: ERROR - {error}")

            self.progress.set(index / len(self.selected_folders))
            self.window.update_idletasks()

        if all_moves:
            self.operation_history.append(all_moves)

        summary = "\n".join(per_folder_summary)
        messagebox.showinfo(
            "Done",
            f"Organized {total_moved} file(s) across {len(self.selected_folders)} folder(s).\n\n{summary}",
        )

    def undo_last_operation(self) -> None:
        if not self.operation_history:
            messagebox.showinfo("Undo", "Nothing to undo.")
            return

        last_operation = self.operation_history.pop()
        restored = 0
        skipped = 0

        for move in reversed(last_operation):
            moved_path = move["to"]
            original_path = move["from"]

            if not os.path.exists(moved_path):
                skipped += 1
                continue

            restore_path = original_path if not os.path.exists(original_path) else make_unique_path(original_path)
            os.makedirs(os.path.dirname(restore_path), exist_ok=True)
            shutil.move(moved_path, restore_path)
            restored += 1

        messagebox.showinfo(
            "Undo",
            f"Restored {restored} file(s) from the most recent organize action."
            + (f"\nSkipped {skipped} missing file(s)." if skipped else ""),
        )


def main() -> None:
    window = ctk.CTk()
    FileOrganizerApp(window)
    window.mainloop()


if __name__ == "__main__":
    main()
