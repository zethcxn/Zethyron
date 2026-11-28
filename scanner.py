# scanner.py
import subprocess
import ipaddress
from logger import SilentLogger
from network_utils import get_local_gateway, get_network_from_gateway

logger = SilentLogger()

def scan_network(network_range):
    """
    Belirtilen ağ aralığında canlı cihazları tarar.
    Ping atarak bulur. Root gerektirmez.
    """
    logger.info(f"Ağ taraması başlatılıyor: {network_range}")
    
    network = ipaddress.ip_network(network_range, strict=False)
    devices = []
    
    # Her IP için ping at
    for ip in network.hosts():
        ip_str = str(ip)
        # -c 1: 1 paket, -W 1: 1 saniye bekle
        cmd = ['ping', '-c', '1', '-W', '1', ip_str]
        
        try:
            result = subprocess.run(cmd, capture_output=True, timeout=2)
            if result.returncode == 0:
                devices.append({"ip": ip_str, "status": "online"})
        except Exception:
            pass
            
    logger.success(f"{len(devices)} cihaz bulundu.")
    return devices

def auto_scan():
    """
    Otomatik olarak gateway'i bul ve ağ taraması yap.
    """
    gateway = get_local_gateway()
    if not gateway:
        logger.error("Gateway bulunamadı. Manuel IP girin.")
        return None
        
    logger.info(f"Gateway: {gateway}")
    network_range = get_network_from_gateway(gateway)
    
    if not network_range:
        logger.error("Ağ aralığı hesaplanamadı.")
        return None
        
    logger.info(f"Ağ aralığı: {network_range}")
    return scan_network(network_range)
