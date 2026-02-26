import socket
from concurrent.futures import ThreadPoolExecutor

target = "127.0.0.1"
ports = range(1, 1025) 

def scan_port(port):
    s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is open")

    s.close()

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, ports)