import os
import sys
import shutil
import threading
import math
import tkinter as tk
from tkinter import filedialog, messagebox

DLL_NAME = "steam_api.dll"

APP_NAME = "DigitalBreaker"
VERSION = "1.0.0"

BG = "#080B11"
PANEL = "#0E131C"
PANEL_2 = "#111823"
BORDER = "#202938"

WHITE = "#F4F7FB"
MUTED = "#718096"

BLUE = "#4D8DFF"
BLUE_HOVER = "#639BFF"

GREEN = "#35D39A"
RED = "#FF5C6C"
YELLOW = "#F5C451"

def resource_path(name):
    if getattr(sys, "frozen", False):
        base = getattr(
            sys,
            "_MEIPASS",
            os.path.dirname(sys.executable)
        )
    else:
        base = os.path.dirname(
            os.path.abspath(DLL_NAME)
        )

    return os.path.join(base, name)


DLL_PATH = resource_path(DLL_NAME)

root = tk.Tk()

root.title(
    f"{APP_NAME}  •  File Engine"
)

root.geometry("620x500")
root.resizable(False, False)
root.configure(bg=BG)

running = False
pulse = 0.0

def log_message(text):
    console.insert(
        "end",
        text + "\n"
    )

    console.see("end")


def safe_log(text):
    root.after(
        0,
        lambda t=text: log_message(t)
    )

def select_folder():

    path = filedialog.askdirectory(
        title="Select target directory"
    )

    if not path:
        return

    target_entry.delete(
        0,
        "end"
    )

    target_entry.insert(
        0,
        path
    )

    status_label.config(
        text="● DIRECTORY SELECTED",
        fg=BLUE
    )

    log_message(
        "Target: " + path
    )

def update_counter(value):

    root.after(
        0,
        lambda v=value:
        counter_label.config(
            text=f"{v} found"
        )
    )

def update_progress(value):

    def update():
        progress_bar.place(
            relwidth=max(
                0.0,
                min(1.0, value)
            )
        )

    root.after(
        0,
        update
    )

def finish(
    found,
    replaced,
    errors
):
    global running

    running = False

    progress_bar.place(
        relwidth=1.0
    )

    counter_label.config(
        text=f"{replaced} replaced"
    )

    details_label.config(
        text=(
            f"Found {found}  •  "
            f"Replaced {replaced}  •  "
            f"Errors {errors}"
        )
    )

    run_button.config(
        state="normal",
        text="SCAN & REPLACE"
    )

    if errors:

        status_label.config(
            text="● COMPLETED WITH ERRORS",
            fg=YELLOW
        )

        module_status.config(
            text="PARTIAL",
            fg=YELLOW
        )

    elif found == 0:

        status_label.config(
            text="● NOTHING FOUND",
            fg=YELLOW
        )

        module_status.config(
            text="NOT FOUND",
            fg=YELLOW
        )

    else:
        status_label.config(
            text="● COMPLETE",
            fg=GREEN
        )

        module_status.config(
            text="DONE",
            fg=GREEN


        )

def fail(error):

    global running

    running = False

    run_button.config(
        state="normal",
        text="TRY AGAIN"
    )

    status_label.config(
        text="● ERROR",
        fg=RED
    )

    module_status.config(
        text="ERROR",
        fg=RED
    )

    details_label.config(
        text="Operation failed"
    )

    messagebox.showerror(
        "Nexus",
        "Operation failed:\n\n" + error
    )

def worker(
    target,
    create_backup,
    case_sensitive
):

    found = 0
    replaced = 0
    errors = 0

    try:

        source = os.path.abspath(
            DLL_PATH
        )

        source_real = os.path.realpath(
            source
        )

        safe_log(
            "Scan started..."
        )

        for (
            current_dir,
            dir_names,
            filenames
        ) in os.walk(target):

            for filename in filenames:

                if case_sensitive:

                    match = (
                        filename == DLL_NAME
                    )

                else:

                    match = (
                        filename.lower()
                        ==
                        DLL_NAME.lower()
                    )

                if not match:
                    continue

                destination = os.path.abspath(
                    os.path.join(
                        current_dir,
                        filename
                    )
                )

                # Не обрабатываем сам встроенный DLL.
                if (
                    os.path.realpath(destination)
                    == source_real
                ):
                    continue

                found += 1

                update_counter(
                    found
                )

                try:

                    if create_backup:

                        backup_path = (
                            destination
                            + ".bak"
                        )

                        if not os.path.exists(
                            backup_path
                        ):

                            shutil.copy2(
                                destination,
                                backup_path
                            )

                            safe_log(
                                "Backup created: "
                                + backup_path
                            )

                    shutil.copy2(
                        source,
                        destination
                    )

                    replaced += 1

                    safe_log(
                        "Replaced: "
                        + destination
                    )

                except PermissionError as error:

                    errors += 1

                    safe_log(
                        "Permission denied: "
                        + str(error)
                    )

                except OSError as error:

                    errors += 1

                    safe_log(
                        "File error: "
                        + str(error)
                    )

                except Exception as error:

                    errors += 1

                    safe_log(
                        "Error: "
                        + str(error)
                    )

            update_progress(
                min(
                    0.95,
                    (found % 100) / 100.0
                )
            )

        root.after(
            0,
            lambda:
            finish(
                found,
                replaced,
                errors
            )
        )

    except Exception as error:

        root.after(
            0,
            lambda e=str(error):
            fail(e)
        )

def start_operation():

    global running

    if running:
        return

    target = target_entry.get().strip()

    if not target:

        messagebox.showwarning(
            "Nexus",
            "Select a target directory first."
        )

        return

    if not os.path.isdir(target):

        messagebox.showerror(
            "Nexus",
            "The target directory does not exist."
        )

        return

    if not os.path.isfile(DLL_PATH):

        messagebox.showerror(
            "Nexus",
            f"Embedded DLL was not found:\n\n"
            f"{DLL_NAME}\n\n"
            f"Place the DLL next to main.py "
            f"before building the EXE."
        )

        return

    running = True

    run_button.config(
        state="disabled",
        text="SCANNING..."
    )

    status_label.config(
        text="● SCANNING",
        fg=BLUE
    )

    module_status.config(
        text="WORKING",
        fg=BLUE
    )

    details_label.config(
        text="Searching target and subfolders..."
    )

    counter_label.config(
        text="0 found"
    )

    progress_bar.place(
        relwidth=0.0
    )

    log_message(
        "----------------------------------------"
    )

    log_message(
        "Operation started"
    )

    thread = threading.Thread(
        target=worker,
        args=(
            target,
            backup_var.get(),
            case_var.get()
        ),
        daemon=True
    )

    thread.start()

def animate():

    global pulse

    pulse += 0.08

    value = (
        math.sin(pulse) + 1.0
    ) / 2.0

    if running:

        if value > 0.5:
            color = "#70A8FF"
        else:
            color = BLUE

    else:

        color = GREEN

    online_label.config(
        fg=color
    )

    root.after(
        40,
        animate
    )

header = tk.Frame(
    root,
    bg=BG
)

header.pack(
    fill="x",
    padx=24,
    pady=(20, 12)
)

tk.Label(
    header,
    text=APP_NAME,
    bg=BG,
    fg=WHITE,
    font=("Arial", 17, "bold")
).pack(
    side="left"
)

tk.Label(
    header,
    text="FILE ENGINE",
    bg=BG,
    fg=MUTED,
    font=("Arial", 8, "bold")
).pack(
    side="left",
    padx=9,
    pady=(5, 0)
)

online_label = tk.Label(
    header,
    text="● ONLINE",
    bg=BG,
    fg=GREEN,
    font=("Arial", 8, "bold")
)

online_label.pack(
    side="right"
)


# MAIN CARD

main_card = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground=BORDER,
    highlightthickness=1
)

main_card.pack(
    fill="both",
    expand=True,
    padx=24,
    pady=4
)


# MODULE

tk.Label(
    main_card,
    text="EMBEDDED MODULE",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 8, "bold")
).pack(
    anchor="w",
    padx=20,
    pady=(18, 7)
)

module_frame = tk.Frame(
    main_card,
    bg=PANEL_2,
    highlightbackground=BORDER,
    highlightthickness=1
)

module_frame.pack(
    fill="x",
    padx=20
)

tk.Label(
    module_frame,
    text="◇",
    bg=PANEL_2,
    fg=BLUE,
    font=("Arial", 17)
).pack(
    side="left",
    padx=(14, 10),
    pady=10
)

module_text = tk.Frame(
    module_frame,
    bg=PANEL_2
)
module_text.pack(
    side="left",
    pady=8
)

tk.Label(
    module_text,
    text=DLL_NAME,
    bg=PANEL_2,
    fg=WHITE,
    font=("Arial", 10, "bold")
).pack(
    anchor="w"
)

details_label = tk.Label(
    module_text,
    text="Embedded resource",
    bg=PANEL_2,
    fg=MUTED,
    font=("Arial", 8)
)

details_label.pack(
    anchor="w",
    pady=(2, 0)
)

module_status = tk.Label(
    module_frame,
    text="READY",
    bg=PANEL_2,
    fg=GREEN,
    font=("Arial", 8, "bold")
)

module_status.pack(
    side="right",
    padx=14
)


# TARGET DIRECTORY

tk.Label(
    main_card,
    text="TARGET DIRECTORY",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 8, "bold")
).pack(
    anchor="w",
    padx=20,
    pady=(16, 7)
)

target_frame = tk.Frame(
    main_card,
    bg=PANEL_2,
    highlightbackground=BORDER,
    highlightthickness=1
)

target_frame.pack(
    fill="x",
    padx=20
)

target_entry = tk.Entry(
    target_frame,
    bg=PANEL_2,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    font=("Arial", 9)
)

target_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=12,
    ipady=9
)

tk.Button(
    target_frame,
    text="BROWSE",
    command=select_folder,
    bg="#182B4D",
    fg="#8DB7FF",
    activebackground="#223A66",
    activeforeground=WHITE,
    relief="flat",
    borderwidth=0,
    font=("Arial", 8, "bold"),
    padx=12
).pack(
    side="right",
    padx=5,
    pady=5,
    ipady=5
)


# OPTIONS

options = tk.Frame(
    main_card,
    bg=PANEL
)

options.pack(
    fill="x",
    padx=20,
    pady=(14, 0)
)

backup_var = tk.BooleanVar(
    value=True
)

tk.Checkbutton(
    options,
    text="Create .BAK backup",
    variable=backup_var,
    bg=PANEL,
    fg=MUTED,
    selectcolor=PANEL_2,
    activebackground=PANEL,
    activeforeground=WHITE,
    font=("Arial", 8)
).pack(
    side="left"
)

case_var = tk.BooleanVar(
    value=False
)

tk.Checkbutton(
    options,
    text="Case sensitive",
    variable=case_var,
    bg=PANEL,
    fg=MUTED,
    selectcolor=PANEL_2,
    activebackground=PANEL,
    activeforeground=WHITE,
    font=("Arial", 8)
).pack(
    side="left",
    padx=18
)


# PROGRESS

progress_bg = tk.Frame(
    main_card,
    bg="#19212D",
    height=3
)

progress_bg.pack(
    fill="x",
    padx=20,
    pady=(14, 0)
)

progress_bar = tk.Frame(
    progress_bg,
    bg=BLUE,
    height=3
)

progress_bar.place(
    x=0,
    y=0,
    relwidth=0.0,
    relheight=1.0
)


# BUTTON

run_button = tk.Button(
    main_card,
    text="SCAN & REPLACE",
    command=start_operation,
    bg=BLUE,
    fg=WHITE,
    activebackground=BLUE_HOVER,
    activeforeground=WHITE,
    relief="flat",
    borderwidth=0,
    font=("Arial", 9, "bold"),
    cursor="hand2"
)

run_button.pack(
    fill="x",
    padx=20,
    pady=(14, 8),
    ipady=10
)


# STATUS

bottom = tk.Frame(
    main_card,
    bg=PANEL
)

bottom.pack(
    fill="x",
    padx=20,
    pady=(0, 12)
)

status_label = tk.Label(
    bottom,
    text="● READY",
    bg=PANEL,
    fg=GREEN,
    font=("Arial", 8, "bold")
)

status_label.pack(
    side="left"
)

counter_label = tk.Label(
    bottom,
    text="0 files",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 8)
)

counter_label.pack(
    side="left",
    padx=15
)

tk.Label(
    bottom,
    text="v" + VERSION,
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 8)
).pack(
    side="right"
)


# LOG

log_frame = tk.Frame(
    root,
    bg=BG
)

log_frame.pack(
    fill="x",
    padx=24,
    pady=(8, 10)
)

console = tk.Text(
    log_frame,
    height=4,
    bg="#090D16",
    fg="#38BDF8",
    insertbackground=WHITE,
    relief="flat",
    font=("Consolas", 8),
    borderwidth=0
)

console.pack(
    fill="x"
)

log_message(
    "Nexus ready. Embedded module: "
    + DLL_NAME
)


# START ANIMATION

root.after(
    40,
    animate
)


# START GUI

root.mainloop()