# chat.py
import customtkinter as ctk

class ChatTab:
    def __init__(self, parent):
        self.tab = parent.add("Chat")
        self.connected_ip = None

        self.textbox = ctk.CTkTextbox(self.tab, height=200)
        self.textbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.textbox.insert("end", "Welcome to chat!\n")
        self.textbox.configure(state="disabled")

        self.bottom_frame = ctk.CTkFrame(self.tab, fg_color="transparent")
        self.bottom_frame.pack(fill="x", padx=10, pady=10)

        self.entry = ctk.CTkEntry(self.bottom_frame, placeholder_text="Type your message...")
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.send_btn = ctk.CTkButton(self.bottom_frame, text="Send", command=self.send_message)
        self.send_btn.pack(side="right")

    def set_connection(self, ip):
        """Called when a device is connected"""
        self.connected_ip = ip
        self.textbox.configure(state="normal")
        self.textbox.insert("end", f"🔗 Connected to {ip}\n")
        self.textbox.configure(state="disabled")

    def send_message(self):
        msg = self.entry.get().strip()
        if not msg:
            return

        if not self.connected_ip:
            self.textbox.configure(state="normal")
            self.textbox.insert("end", "⚠️ Not connected to any device!\n")
            self.textbox.configure(state="disabled")
            return

        # Show message in chat box
        self.textbox.configure(state="normal")
        self.textbox.insert("end", f"You -> {self.connected_ip}: {msg}\n")
        self.textbox.configure(state="disabled")
        self.entry.delete(0, "end")

        # 🔑 Here you would add real socket send code
