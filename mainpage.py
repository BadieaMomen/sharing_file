# main.py
import customtkinter as ctk
from devicess import DevicesTab
from chat import ChatTab

class FileApp:
    def __init__(self):
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("green")

        self.window = ctk.CTk()
        self.window.title("Chat with transfer files")
        self.window.geometry("900x500")

        self.setup()
        self.window.mainloop()

    def setup(self):
        self.right_frame = ctk.CTkFrame(master=self.window, corner_radius=10)
        self.right_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.tabview = ctk.CTkTabview(self.right_frame)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=10)

        # Chat tab
        self.chat_tab = ChatTab(self.tabview)

        # Devices tab with callback
        self.devices_tab = DevicesTab(self.tabview, self.on_device_connected)

        # Other tabs
        self.tabview.add("Share File")
        self.tabview.add("Video Call")
        self.tabview.add("Audio Call")

        self.tabview.set("Devices")

    def on_device_connected(self, ip):
        """Called when DevicesTab connects to an IP"""
        self.chat_tab.set_connection(ip)
        self.tabview.set("Chat")  # auto-switch to Chat tab


if __name__ == "__main__":
    FileApp()
