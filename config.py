
# Python Honeypot Configuration

HOST = "127.0.0.1"
PORT = 2222

LOG_FILE = "connections.csv"

BUFFER_SIZE = 1024
ENCODING = "utf-8"

MAX_CONNECTIONS = 100

BANNER = b"SSH-2.0-Python-Honeypot\r\n"
