import customtkinter as ctk
import logging

logger = logging.getLogger(__name__)

class BriefingWindow(ctk.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.title("Context Resurrection Agent")
        
        # Window size and position (bottom right corner)
        window_width = 420
        window_height = 320
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = screen_width - window_width - 20
        y = screen_height - window_height - 60
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Always on top
        self.attributes("-topmost", True)
        self.resizable(False, False)
        
        # Withdraw initially so it's invisible until needed
        self.withdraw()

        # UI Elements
        self.header_label = ctk.CTkLabel(self, text="Context Resurrection Agent", font=ctk.CTkFont(size=14, weight="bold"))
        self.header_label.pack(pady=(15, 5), padx=20, anchor="w")
        
        self.meta_label = ctk.CTkLabel(self, text="Meta info", font=ctk.CTkFont(size=11), text_color="gray")
        self.meta_label.pack(pady=0, padx=20, anchor="w")
        
        self.text_box = ctk.CTkTextbox(self, width=380, height=180, font=ctk.CTkFont(size=12))
        self.text_box.pack(pady=10, padx=20)
        
        self.dismiss_btn = ctk.CTkButton(self, text="Got it — dismiss", command=self.hide_window, fg_color="#4CAF50", hover_color="#45a049")
        self.dismiss_btn.pack(pady=10)
        
        self.protocol("WM_DELETE_WINDOW", self.hide_window)

    def show_briefing(self, briefing: str, snapshot: dict):
        # Update meta info
        meta_text = f"Away: {snapshot.get('idle_minutes', 0)} min  |  Branch: {snapshot.get('branch', 'unknown')}"
        self.meta_label.configure(text=meta_text)
        
        # Update text box
        self.text_box.configure(state="normal")
        self.text_box.delete("0.0", "end")
        self.text_box.insert("0.0", briefing)
        self.text_box.configure(state="disabled")
        
        # Show window
        self.deiconify()
        self.lift()
        self.attributes("-topmost", True)
        logger.info("Displayed briefing modal.")

    def hide_window(self):
        self.withdraw()
        logger.info("Briefing modal dismissed.")