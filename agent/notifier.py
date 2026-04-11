import tkinter as tk
import threading

def show_briefing_modal(briefing: str, snapshot: dict):
    """Shows briefing in a popup window — runs in separate thread"""
    thread = threading.Thread(target=_create_window, 
                             args=(briefing, snapshot), 
                             daemon=True)
    thread.start()

def _create_window(briefing: str, snapshot: dict):
    root = tk.Tk()
    root.title("Context Resurrection Agent")

    # Window size and position (bottom right corner)
    window_width = 420
    window_height = 320
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = screen_width - window_width - 20
    y = screen_height - window_height - 60
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # Always on top
    root.attributes("-topmost", True)
    root.configure(bg="#1e1e2e")
    root.resizable(False, False)

    # Header bar
    header = tk.Frame(root, bg="#313244", pady=8)
    header.pack(fill="x")

    title_label = tk.Label(
        header,
        text="  Context Resurrection Agent",
        bg="#313244",
        fg="#cdd6f4",
        font=("Segoe UI", 11, "bold"),
        anchor="w"
    )
    title_label.pack(side="left", padx=8)

    # Close button
    close_btn = tk.Button(
        header,
        text="  X  ",
        bg="#313244",
        fg="#f38ba8",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        activebackground="#f38ba8",
        activeforeground="#1e1e2e",
        command=root.destroy
    )
    close_btn.pack(side="right", padx=8)

    # Meta info bar
    meta_frame = tk.Frame(root, bg="#181825", pady=6)
    meta_frame.pack(fill="x")

    meta_text = f"  Away: {snapshot['idle_minutes']} min  |  Branch: {snapshot['branch']}"
    meta_label = tk.Label(
        meta_frame,
        text=meta_text,
        bg="#181825",
        fg="#6c7086",
        font=("Segoe UI", 9),
        anchor="w"
    )
    meta_label.pack(fill="x", padx=12)

    # Divider
    tk.Frame(root, bg="#313244", height=1).pack(fill="x")

    # Briefing text area
    text_frame = tk.Frame(root, bg="#1e1e2e", padx=16, pady=12)
    text_frame.pack(fill="both", expand=True)

    text_box = tk.Text(
        text_frame,
        bg="#1e1e2e",
        fg="#cdd6f4",
        font=("Segoe UI", 10),
        relief="flat",
        wrap="word",
        cursor="arrow",
        selectbackground="#313244",
        padx=4,
        pady=4
    )
    text_box.pack(fill="both", expand=True)
    text_box.insert("1.0", briefing)
    text_box.config(state="disabled")  # read only

    # Bottom dismiss button
    dismiss_btn = tk.Button(
        root,
        text="Got it — dismiss",
        bg="#313244",
        fg="#a6e3a1",
        font=("Segoe UI", 10),
        relief="flat",
        cursor="hand2",
        pady=8,
        activebackground="#a6e3a1",
        activeforeground="#1e1e2e",
        command=root.destroy
    )
    dismiss_btn.pack(fill="x", padx=16, pady=12)

    root.mainloop()