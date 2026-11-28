# port_scanner.py
import socket
from logger import SilentLogger

logger = SilentLogger()

def get_open_ports(ip):
    """
    TCP Connect ile port taraması yapar.
    Root gerektirmez.
    """
    ports = [21, 22, 80, 443, 445, 3389, 8080]
    open_ports = []
    
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
        
    return open_ports
