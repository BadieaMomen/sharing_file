# sharefile.py
import customtkinter as ctk

class ShareFileTab:
    def __init__(self, parent):
        self.tab = parent.add("Share File")

        self.label = ctk.CTkLabel(self.tab, text="Drop or select a file to share")
        self.label.pack(pady=20)

        self.upload_btn = ctk.CTkButton(self.tab, text="Choose File")
        self.upload_btn.pack()
