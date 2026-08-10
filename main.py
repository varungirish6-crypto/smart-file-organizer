import os
import shutil
import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
ctk.set_appearance_mode("dark")      # "light" or "system" also work
ctk.set_default_color_theme("blue")  # blue, green, dark-blue
move_history = []

FILE_TYPES = {
  

    # Images
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
        ".webp", ".heic", ".heif", ".svg", ".ico", ".raw", ".cr2",
        ".nef", ".arw", ".dng"
    ],

    # Documents
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt",
        ".pages", ".tex", ".md"
    ],

    # Spreadsheets
    "Spreadsheets": [
        ".xls", ".xlsx", ".csv", ".ods", ".numbers"
    ],

    # Presentations
    "Presentations": [
        ".ppt", ".pptx", ".odp", ".key"
    ],

    # Videos
    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv",
        ".webm", ".mpeg", ".mpg", ".3gp", ".m4v", ".ts"
    ],

    # Music
    "Music": [
        ".mp3", ".wav", ".aac", ".flac", ".ogg",
        ".m4a", ".wma", ".aiff", ".mid", ".midi"
    ],

    # Archives
    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz",
        ".bz2", ".xz", ".iso", ".cab"
    ],

    # Python
    "Python Files": [
        ".py", ".pyw", ".pyc", ".ipynb"
    ],

    # Java
    "Java": [
        ".java", ".class", ".jar"
    ],

    # C/C++
    "C C++": [
        ".c", ".cpp", ".cc", ".h", ".hpp", ".ino"
    ],

    # Web Development
    "Web": [
        ".html", ".htm", ".css", ".js",
        ".ts", ".jsx", ".tsx", ".php",
        ".asp", ".aspx", ".jsp"
    ],

    # Mobile Development
    "Android": [
        ".apk", ".aab"
    ],

    # Apple
    "Apple": [
        ".ipa", ".dmg"
    ],

    # Executables
    "Applications": [
        ".exe", ".msi", ".bat", ".cmd", ".com"
    ],

    # Fonts
    "Fonts": [
        ".ttf", ".otf", ".woff", ".woff2", ".eot"
    ],

    # Databases
    "Databases": [
        ".db", ".sqlite", ".sqlite3",
        ".mdb", ".accdb", ".sql"
    ],

    # Data Files
    "Data": [
        ".json", ".xml", ".yaml", ".yml", ".toml"
    ],

    # Config Files
    "Config": [
        ".ini", ".cfg", ".conf", ".env"
    ],

    # Logs
    "Logs": [
        ".log"
    ],

    # Torrents
    "Torrents": [
        ".torrent"
    ],

    # E-books
    "Ebooks": [
        ".epub", ".mobi", ".azw3"
    ],

    # CAD
    "CAD": [
        ".dwg", ".dxf", ".step", ".stl", ".obj"
    ],

    # Photoshop / Design
    "Design": [
        ".psd", ".ai", ".xd", ".fig", ".sketch"
    ],

    # Virtual Machines
    "Virtual Machines": [
        ".vdi", ".vmdk", ".ova", ".ovf"
    ],

    # Game Disc Images
    "Game ISOs": [
        ".iso", ".cue", ".bin", ".img", ".mdf", ".nrg", ".ccd"
    ],

    # ROMs
    "Game ROMs": [
        ".nes", ".sfc", ".smc", ".gba", ".gb", ".gbc",
        ".nds", ".3ds", ".n64", ".z64", ".v64",
        ".gen", ".md", ".sms", ".gg",
        ".pce", ".ws", ".wsc",
        ".ngp", ".ngc",
        ".chd"
    ],

    # PSP
    "PSP Games": [
        ".cso", ".pbp"
    ],

    # PlayStation
    "PlayStation": [
        ".iso", ".bin", ".cue", ".img", ".pbp"
    ],

    # PlayStation 2
    "PS2": [
        ".iso"
    ],

    # PlayStation 3
    "PS3": [
        ".pkg", ".ps3"
    ],

    # PlayStation 4
    "PS4": [
        ".pkg"
    ],

    # PlayStation 5
    "PS5": [
        ".pkg"
    ],

    # Xbox
    "Xbox": [
        ".xex", ".xiso"
    ],

    # Nintendo Switch
    "Nintendo Switch": [
        ".nsp", ".xci"
    ],

    # Nintendo Wii
    "Wii": [
        ".wbfs", ".wad"
    ],

    # Nintendo GameCube
    "GameCube": [
        ".gcm", ".iso"
    ],

    # Sega
    "Sega": [
        ".cdi", ".gdi"
    ],

    # Emulator Saves
    "Game Saves": [
        ".sav", ".state", ".srm", ".dsv", ".fla"
    ],

    # Mods
    "Game Mods": [
        ".pak", ".mod", ".esp", ".esm"
    ],
    # Email Files
    "Emails": [
        ".eml", ".msg", ".pst", ".ost", ".mbox"
    ],

# GIS / Maps
"GIS": [
    ".shp", ".dbf", ".prj", ".geojson", ".kml", ".kmz", ".gpx"
],

# Scientific Data
"Scientific": [
    ".mat", ".h5", ".hdf5", ".nc", ".fits"
],

# 3D Printing
"3D Printing": [
    ".stl", ".gcode", ".3mf", ".amf"
],

# PCB / Electronics
"Electronics": [
    ".sch", ".pcb", ".brd", ".kicad_pcb", ".kicad_sch", ".gerber"
],

# Video Editing
"Video Projects": [
    ".prproj", ".aep", ".veg", ".drp", ".fcpxml"
],

# Audio Projects
"Audio Projects": [
    ".als", ".flp", ".logicx", ".band"
],

# Design Projects
"Design Projects": [
    ".indd", ".idml", ".cdr", ".xcf"
],

# Blender / Animation
"Animation": [
    ".blend", ".blend1", ".max", ".ma", ".mb"
],

# Backup Files
"Backups": [
    ".bak", ".backup", ".old", ".tmp"
],

# Temporary Files
"Temporary": [
    ".tmp", ".temp", ".cache"
],

# Browser Files
"Browser": [
    ".crdownload", ".part"
],

# Disk Images
"Disk Images": [
    ".vhd", ".vhdx", ".dmg", ".toast"
],

# Certificates
"Certificates": [
    ".pem", ".crt", ".cer", ".pfx", ".p12", ".csr", ".key"
],

# Scripts
"Scripts": [
    ".sh", ".ps1", ".vbs", ".cmd", ".bat"
],

# Linux Packages
"Linux Packages": [
    ".deb", ".rpm", ".pkg.tar.zst", ".snap", ".flatpak"
],

# Mac Applications
"Mac": [
    ".app", ".dmg", ".pkg"
],

# Android Studio
"Android Projects": [
    ".gradle", ".keystore"
],

# Docker
"Docker": [
    ".dockerfile", ".dockerignore"
],

# Virtualization
"Containers": [
    ".ova", ".ovf", ".vdi", ".vmdk", ".qcow2"
],

# Torrent Metadata
"Torrent Data": [
    ".torrent", ".magnet"
],

# Subtitles
"Subtitles": [
    ".srt", ".ass", ".ssa", ".sub", ".idx"
],

# Lyrics
"Lyrics": [
    ".lrc"
],

# Financial Files
"Finance": [
    ".qif", ".qfx", ".ofx"
],

# Calendar
"Calendar": [
    ".ics", ".ical"
],

# Contacts
"Contacts": [
    ".vcf"
],
"Medical": [
    ".dcm", ".dicom", ".nii", ".nii.gz"
],

# GIS / Mapping
"Maps": [
    ".shp", ".geojson", ".kml", ".kmz", ".gpx"
],

# Statistical Data
"Statistics": [
    ".sav", ".sas7bdat", ".dta", ".rdata", ".rds"
],

# Machine Learning
"Machine Learning": [
    ".h5", ".hdf5", ".onnx", ".pb", ".tflite", ".ckpt",
    ".pth", ".pt", ".joblib", ".pkl"
],

# CAD
"CAD": [
    ".dwg", ".dxf", ".iges", ".igs", ".step", ".stp"
],

# 3D Models
"3D Models": [
    ".obj", ".fbx", ".3ds", ".blend", ".glb", ".gltf"
],

# 3D Printing
"3D Printing": [
    ".stl", ".3mf", ".amf", ".gcode"
],

# PCB / Electronics
"PCB": [
    ".brd", ".sch", ".kicad_pcb", ".kicad_sch",
    ".gbr", ".gerber"
],

# Firmware
"Firmware": [
    ".hex", ".bin", ".elf", ".uf2"
],

# Embedded Systems
"Embedded": [
    ".ino"
],

# Virtual Machines
"Virtual Machines": [
    ".vdi", ".vmdk", ".vhd", ".vhdx", ".ova",
    ".ovf", ".qcow2"
],

# Containers
"Containers": [
    ".dockerfile", ".dockerignore"
],

# Linux Packages
"Linux": [
    ".deb", ".rpm", ".appimage", ".snap",
    ".flatpak"
],

# macOS
"macOS": [
    ".app", ".pkg", ".dmg"
],

# Windows
"Windows": [
    ".exe", ".msi", ".cab", ".appxbundle",
    ".appx"
],

# Browser
"Browser": [
    ".crdownload", ".part"
],

# Certificates
"Certificates": [
    ".pem", ".crt", ".cer", ".csr",
    ".pfx", ".p12", ".key"
],

# Fonts
"Fonts": [
    ".ttf", ".otf", ".woff",
    ".woff2", ".eot"
],

# Logs
"Logs": [
    ".log", ".trace"
],

# Temporary Files
"Temporary": [
    ".tmp", ".temp", ".cache"
],

# Backups
"Backups": [
    ".bak", ".backup", ".old"
],

# Email
"Email": [
    ".eml", ".msg", ".pst", ".ost", ".mbox"
],

# Calendar
"Calendar": [
    ".ics"
],

# Contacts
"Contacts": [
    ".vcf"
],

# eBooks
"E-Books": [
    ".epub", ".mobi", ".azw", ".azw3",
    ".fb2", ".cbz", ".cbr"
],

# Subtitles
"Subtitles": [
    ".srt", ".ass", ".ssa",
    ".sub", ".idx"
],

# Financial
"Finance": [
    ".qif", ".qfx", ".ofx"
],

# Torrents
"Torrents": [
    ".torrent"
],

# Shortcuts
"Shortcuts": [
    ".lnk", ".url", ".desktop"
],

# Unity
"Unity": [
    ".unity", ".prefab", ".asset", ".mat", ".anim",
    ".controller", ".unitypackage"
],

# Unreal Engine
"Unreal Engine": [
    ".uasset", ".umap", ".uproject", ".pak"
],

# Godot
"Godot": [
    ".godot", ".tscn", ".tres", ".res"
],

# Roblox
"Roblox": [
    ".rbxl", ".rbxlx", ".rbxm"
],

# Minecraft
"Minecraft": [
    ".mcworld", ".mcpack", ".mcaddon",
    ".mcr", ".mca", ".schem"
],

# OBS Studio
"OBS": [
    ".mkv", ".flv", ".obs"
],

# Adobe
"Adobe": [
    ".psd", ".psb", ".ai", ".indd",
    ".aep", ".prproj", ".lrtemplate",
    ".xmp", ".abr", ".atn"
],

# Autodesk
"Autodesk": [
    ".dwg", ".dxf", ".fbx", ".max",
    ".ipt", ".iam", ".idw"
],

# Blender
"Blender": [
    ".blend", ".blend1"
],

# GIS
"GIS": [
    ".shp", ".shx", ".dbf",
    ".prj", ".geojson", ".osm"
],

# AI Models
"AI Models": [
    ".onnx", ".pth", ".pt",
    ".ckpt", ".safetensors",
    ".gguf", ".ggml", ".tflite"
],

# Jupyter
"Notebooks": [
    ".ipynb"
],

# Virtual Disks
"Virtual Disks": [
    ".vhd", ".vhdx",
    ".vmdk", ".vdi",
    ".qcow2"
],

# Linux ISOs
"Linux Images": [
    ".iso", ".img"
],

# Android
"Android": [
    ".apk", ".aab", ".obb"
],

# Apple
"Apple": [
    ".ipa", ".ipsw", ".dmg"
],

# Browser Extensions
"Browser Extensions": [
    ".crx", ".xpi"
],

# Browser Downloads
"Downloads": [
    ".crdownload", ".part"
],

# Certificates
"Certificates": [
    ".pem", ".crt", ".cer",
    ".csr", ".pfx", ".p12"
],

# Registry
"Registry": [
    ".reg"
],

# Drivers
"Drivers": [
    ".sys", ".inf", ".cat"
],

# Libraries
"Libraries": [
    ".dll", ".so", ".dylib"
],

# Memory Dumps
"Crash Dumps": [
    ".dmp", ".mdmp"
],

# Icons
"Icons": [
    ".ico", ".icns"
],

# Cursor
"Cursors": [
    ".cur", ".ani"
],

# Themes
"Themes": [
    ".theme", ".deskthemepack"
],

# Subtitles
"Subtitles": [
    ".srt", ".ass",
    ".ssa", ".vtt",
    ".sub", ".idx"
],

# Playlists
"Playlists": [
    ".m3u", ".m3u8",
    ".pls", ".xspf"
],

# Camera RAW
"RAW Photos": [
    ".cr3", ".cr2", ".nef",
    ".orf", ".raf", ".rw2",
    ".sr2", ".pef"
],

# Medical
"Medical": [
    ".dcm", ".dicom"
],

# Scientific
"Scientific": [
    ".mat", ".fits",
    ".hdf5", ".nc"
],

# PCB
"PCB": [
    ".gbr", ".gerber",
    ".kicad_pcb",
    ".kicad_sch"
],

# Firmware
"Firmware": [
    ".hex", ".uf2",
    ".elf"
],

# Comics
"Comics": [
    ".cbz", ".cbr"
],

# Password Databases
"Passwords": [
    ".kdbx"
],

# eBooks
"Ebooks": [
    ".epub", ".mobi",
    ".azw3", ".fb2"
]   
 }



def get_category(extension: str) -> str:
    """Return the category name for a given file extension, or 'Others'."""
    extension = extension.lower()
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Others"

def undo_last_operation():

    if not move_history:
        messagebox.showinfo(
            "Undo",
            "Nothing to undo."
        )
        return

    while move_history:

        move = move_history.pop()

        if os.path.exists(move["to"]):
            shutil.move(
                move["to"],
                move["from"]
            )

    messagebox.showinfo(
        "Undo",
        "All files restored successfully!"
    )

def organize_folder(folder_path: str) -> int:
    """
    Move every file in `folder_path` into category subfolders.
    Returns the number of files moved.
    """
    moved = 0
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip directories and hidden files.
        if not os.path.isfile(file_path) or filename.startswith("."):
            continue

        category = get_category(os.path.splitext(filename)[1])
        dest_dir = os.path.join(folder_path, category)

        os.makedirs(dest_dir, exist_ok=True)
        destination = os.path.join(dest_dir, filename)

        shutil.move(file_path, destination)

        move_history.append(
            {
                "from": file_path,
                "to": destination
            }
        )
        moved += 1

    return moved


def select_folders() -> None:
    """Open a dialog to pick one or more folders, then organize each of them."""
    selected = filedialog.askdirectory(
        title="Select a folder to add (repeat to add more)"
    )
    if not selected:
        return

    # Avoid adding the same folder twice.
    if selected not in selected_folders:
        selected_folders.append(selected)
        refresh_folder_list()


def refresh_folder_list() -> None:
    """Re-render the listbox showing the currently selected folders."""
    folder_listbox.delete(0, ctk.END)
    for index, folder in enumerate(selected_folders, start=1):
        folder_listbox.insert(ctk.END, f"{index}. {folder}")
    count_label.config(text=f"{len(selected_folders)} folder(s) selected")


def remove_selected_folder() -> None:
    """Remove the highlighted folder from the selection (does not touch files)."""
    selection = folder_listbox.curselection()
    if not selection:
        messagebox.showwarning("Nothing selected", "Select a folder to remove first.")
        return
    
# ---- UI ----

window = ctk.CTk()
window.title("Smart File Organizer")
window.geometry("560x420")

selected_folders: list[str] = []

def organize_all() -> None:
    """Organize every file inside each selected folder."""

    if not selected_folders:
        messagebox.showwarning(
            "No folders",
            "Please add at least one folder first."
        )
        return

    total_moved = 0
    per_folder_summary = []

    progress.set(0)
    window.update_idletasks()

    for i, folder in enumerate(selected_folders, start=1):
        try:
            count = organize_folder(folder)
            total_moved += count

            per_folder_summary.append(
                f"• {folder}: {count} file(s) moved"
            )

        except Exception as error:
            per_folder_summary.append(
                f"• {folder}: ERROR - {error}"
            )

        progress.set(i / len(selected_folders))
        window.update_idletasks()

    summary = "\n".join(per_folder_summary)

    messagebox.showinfo(
        "Done",
        f"Organized {total_moved} file(s) across "
        f"{len(selected_folders)} folder(s).\n\n"
        f"{summary}"
    )
# Title
title = ctk.CTkLabel(
    window,
    text="Smart File Organizer",
    font=("Arial", 20)
)
title.pack(pady=15)


# Instructions
instructions = ctk.CTkLabel(
    window,
    text="Add the folders you want to organize, then click "
         "'Organize All' to sort their files.",
    font=("Arial", 10),
    wraplength=500,
    justify="center"
)
instructions.pack(pady=5)


# Button frame
button_frame = ctk.CTkFrame(window)
button_frame.pack(pady=10)


# Add Folder button
add_button = ctk.CTkButton(
    button_frame,
    text="➕ Add Folder",
    command=select_folders
)
add_button.grid(row=0, column=0, padx=5)


# Remove Selected button
remove_button = ctk.CTkButton(
    button_frame,
    text="➖ Remove Selected",
    command=remove_selected_folder
)
remove_button.grid(row=0, column=1, padx=5)


# Organize All button
organize_button = ctk.CTkButton(
    button_frame,
    text="✨ Organize All",
    command=organize_all,
    fg_color="#4CAF50",
    text_color="white"
)
organize_button.grid(row=0, column=2, padx=5)


# Undo button
undo_button = ctk.CTkButton(
    button_frame,
    text="↩ Undo",
    command=undo_last_operation
)
undo_button.grid(row=0, column=3, padx=5)


# Folder count
count_label = ctk.CTkLabel(
    window,
    text="0 folder(s) selected",
    font=("Arial", 10)
)
count_label.pack(pady=5)


# Progress bar
progress = ctk.CTkProgressBar(
    window,
    width=400
)
progress.pack(pady=5)
progress.set(0)


# List frame
list_frame = ctk.CTkFrame(window)
list_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# Scrollbar
scrollbar = ctk.CTkScrollbar(list_frame)
scrollbar.pack(side="right", fill="y")


# Folder list
folder_listbox = tk.Listbox(
    list_frame,
    yscrollcommand=scrollbar.set,
    font=("Arial", 10),
    height=10,
    bg="#2b2b2b",
    fg="white",
    selectbackground="#1f6aa5",
    selectforeground="white",
    borderwidth=0,
    highlightthickness=0
)
folder_listbox.pack(
    side="left",
    fill="both",
    expand=True
)

# Connect scrollbar to listbox
scrollbar.configure(
    command=folder_listbox.yview
)


# Start application
window.mainloop()