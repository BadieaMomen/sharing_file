# devices.py
import customtkinter as ctk
import threading, socket, subprocess, platform

class DevicesTab:
    def __init__(self, parent, on_connect_callback):
        """
        parent = tabview
        on_connect_callback = function to call when a device is connected
        """
        self.on_connect_callback = on_connect_callback
        self.connected_ip = None

        self.tab = parent.add("Devices")

        self.scan_btn = ctk.CTkButton(self.tab, text="Scan Network", command=self.scan_network)
        self.scan_btn.pack(pady=10)

        self.devices_list = ctk.CTkTextbox(self.tab, height=200)
        self.devices_list.pack(fill="both", expand=True, padx=10, pady=5)

        self.ip_entry = ctk.CTkEntry(self.tab, placeholder_text="Enter IP address...")
        self.ip_entry.pack(pady=5)

        self.connect_btn = ctk.CTkButton(self.tab, text="Connect", command=self.connect_to_ip)
        self.connect_btn.pack(pady=5)

    def ping(self, ip):
        param = "-n" if platform.system().lower() == "windows" else "-c"
        command = ["ping", param, "1", ip]
        try:
            subprocess.check_output(command, stderr=subprocess.DEVNULL)
            return True
        except subprocess.CalledProcessError:
            return False

    def scan_network(self):
        self.devices_list.configure(state="normal")
        self.devices_list.delete("1.0", "end")
        self.devices_list.insert("end", "Scanning network...\n")
        self.devices_list.configure(state="disabled")

        def scan():
            base_ip = "192.168.1."  # ⚠️ adjust for your network
            for i in range(1, 255):
                ip = base_ip + str(i)
                if self.ping(ip):
                    try:
                        hostname = socket.gethostbyaddr(ip)[0]
                    except socket.herror:
                        hostname = "Unknown"
                    self.devices_list.configure(state="normal")
                    self.devices_list.insert("end", f"Found: {ip} ({hostname})\n")
                    self.devices_list.configure(state="disabled")

        threading.Thread(target=scan, daemon=True).start()

    def connect_to_ip(self):
        ip = self.ip_entry.get().strip()
        if ip:
            self.connected_ip = ip
            self.devices_list.configure(state="normal")
            self.devices_list.insert("end", f" Connected to {ip}\n")
            self.devices_list.configure(state="disabled")

            # Notify main/chat tab
            if self.on_connect_callback:
                self.on_connect_callback(ip)
