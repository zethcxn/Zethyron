# network_utils.py
import subprocess
import socket
from logger import SilentLogger

logger = SilentLogger()

def get_local_gateway():
    """
    Cihazın bağlı olduğu ağın gateway IP'sini bulur.
    Termux (Android) ve Linux/Windows uyumludur.
    """
    try:
        # Termux/Linux için 'ip route' komutu en güveniliridir.
        result = subprocess.run(['ip', 'route'], capture_output=True, text=True)
        
        for line in result.stdout.split('\n'):
            if 'default via' in line:
                parts = line.split()
                if len(parts) > 2:
                    return parts[2]
                    
    except Exception as e:
        logger.error(f"Gateway bulunamadı: {e}")
        
    return None

def get_network_from_gateway(gateway_ip):
    """
    Gateway IP'sinden ağ aralığını hesaplar.
    Örnek: 192.168.1.1 -> 192.168.1.0/24
    """
    if not gateway_ip:
        return None
    
    parts = gateway_ip.split('.')
    if len(parts) != 4:
        return None
        
    # IPv4 /24 subnet varsayımı (ev ağları için standarttır)
    network_prefix = f"{parts[0]}.{parts[1]}.{parts[2]}"
    network_range = f"{network_prefix}.0/24"
    
    return network_range
