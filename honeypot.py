
import socket
from config import HOST, PORT, BUFFER_SIZE, MAX_CONNECTIONS
from logger import HoneypotLogger


class PythonHoneypot:

    def __init__(self):
        self.logger = HoneypotLogger()
        self.total_connections = 0
        self.running = True

    def start(self):

        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
            server.bind((HOST, PORT))
            server.listen(5)
            server.settimeout(1)

            print("=" * 40)
            print("       PYTHON HONEYPOT")
            print("=" * 40)
            print(f"[+] Host: {HOST}")
            print(f"[+] Port: {PORT}")
            print("[+] Monitoring Started")
            print("[+] Press CTRL+C to stop")
            
            while self.running and self.total_connections < MAX_CONNECTIONS:

                try:
                    client, address = server.accept()
                except socket.timeout:
                    continue

                self.total_connections += 1
                ip_address, port = address

                self.logger.log_connection(
                    ip_address,
                    port,
                    "DETECTED"
                )

                try:
                    client.sendall(b"Service unavailable.\r\n")
                    client.recv(BUFFER_SIZE)
                except (ConnectionError, OSError):
                    pass
                finally:
                    client.close()

                print(f"[+] Total Connections: {self.total_connections}")

        except KeyboardInterrupt:
            print("\n[!] Honeypot Stopped")

        except OSError as error:
            print(f"[ERROR] {error}")

        finally:
            server.close()
            print("[+] Server Closed")


if __name__ == "__main__":
    honeypot = PythonHoneypot()
    honeypot.start()
