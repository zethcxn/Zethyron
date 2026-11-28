# main.py
from logger import SilentLogger
from scanner import auto_scan
from port_scanner import get_open_ports
from exploit_web import exploit_web_server
from exploit_ssh import exploit_ssh

logger = SilentLogger()

def main():
    logger.info("="*50)
    logger.info("   Zethyron")
    logger.info("discord.gg/tanrioglu")
    logger.info(".gg/tanrioglu")
    logger.info("/tanrioglu")
    logger.info("="*50)
    
    # 1. Kullanıcıdan IP Al veya Otomatik Bul
    target_ip_input = input("\n[Hedef IP?] (Boş bırakılırsa ağ taraması yapılır): ").strip()
    
    if target_ip_input:
        # Manuel IP Girişi
        target_devices = [{"ip": target_ip_input, "mac": "Unknown"}]
        logger.info(f"Manuel hedef: {target_ip_input}")
    else:
        # Otomatik Ağ Taraması
        logger.info("Otomatik tarama başlatılıyor...")
        target_devices = auto_scan()
        
        if not target_devices:
            logger.error("Cihaz bulunamadı. Çıkılıyor.")
            return

    # 2. Her Cihaz İçin İşlem
    for device in target_devices:
        ip = device["ip"]
        logger.info(f"\n[+] Hedef: {ip}")
        
        # Açık portları kontrol et
        open_ports = get_open_ports(ip)
        
        if not open_ports:
            logger.warning(f"{ip} için yaygın portlar açık değil.")
            continue
            
        logger.info(f"{ip} açık portlar: {open_ports}")
        
        # 3. Otomatik Exploit
        if 80 in open_ports or 443 in open_ports:
            exploit_web_server(ip)
            
        if 22 in open_ports:
            exploit_ssh(ip)
            
        # Kısa bir bekleme süresi
        import time
        time.sleep(1)

    logger.info("\n[+] Tamamlandı.")

if __name__ == "__main__":
    main()
