import socket
from Des import encrypt_text,decrypt_text
import threading
import time
connected=()
class server:
    def __init__(self):
        self.PORT = 5000
        self.BUFFER_SIZE = 4096
        self.KEY = '8bytekey'  # يجب أن تكون 8 بايت لـ DE

    def start_server(self):
        server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

        try:
            server_socket.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1) #   ل
            server_socket.bind(('',self.PORT))
            server_socket.listen(1)

            while True:
                soc,add=server_socket.accept()
                connected.append(add)
                print(f"connected by {add}")
                threading.Thread(target=self.recive,args=(soc,add),daemon=True).start()
        except Exception as e:
            print(f"Error: {e}")

    def recive(self,soc,add):
        try:
            while True:
                data=soc.recv(self.BUFFER_SIZE)
                if not data:
                    break
                decrypted_data=decrypt_text(data,self.KEY)
                return f'Received from {add}: {decrypted_data.decode()}'
            
        except Exception as e:
            print(f"Client {add} disconnected. Error: {e}")
        finally:
            soc.close() # Close the socket
            connected.remove(add) # Remove from connected clients
            return f"Connection with {add} closed."
    def connectedtoPeer(self,ip):
        try:
            client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
            client_socket.connect((ip,self.PORT))
            threading.Thread(target=self.recive,args=(client_socket,ip),daemon=True).start()
            return f"Connected to {ip}"
        except Exception as e:
            return f"Connection to {ip} failed. Error: {e}"
