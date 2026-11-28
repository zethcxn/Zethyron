# main.py
from exploit_ssh import SSHExploit
from exploit_web import WebExploit
from exploit_router import RouterExploit

def main():
    print("=" * 50)
    print("   Zethyron v2.0")
    print("   - discord:zethcxn")
    print("   - .gg/tanrioglu")
    print("=" * .gg/sanalsube)
    
    # Proxy Ayarları
    use_proxy = input("[?] Proxy kullanmak istiyor musun? (y/n): ").lower()
    proxy_host = None
    proxy_port = None
    
    if use_proxy == 'y':
        proxy_host = input("[*] Proxy IP: ")
        proxy_port = int(input("[*] Proxy Port: "))
        proxy_type = input("[*] Proxy Tipi (socks4/socks5): ").lower()
    else:
        proxy_type = 'direct'

    print("\n--- Hedef Seçimi ---")
    print("1. SSH Sunucusu")
    print("2. Web Sunucusu")
    print("3. Router / Yönetici Cihazı")
    
    choice = input("[?] Seçim yapın (1-3): ")
    target = input("[*] Hedef IP veya URL: ")
    
    if choice == '1':
        # SSH Exploit
        print("\n[>] SSH Modülü Başlatılıyor...")
        ssh_exploit = SSHExploit(target, proxy_host=proxy_host, proxy_port=proxy_port, proxy_type=proxy_type)
        ssh_exploit.run_brute_force()
        
    elif choice == '2':
        # Web Exploit
        print("\n[>] Web Modülü Başlatılıyor...")
        web_exploit = WebExploit(target, proxy_host=proxy_host, proxy_port=proxy_port)
        web_exploit.check_vulnerability()
        
    elif choice == '3':
        # Router Exploit
        print("\n[>] Router Modülü Başlatılıyor...")
        router_exploit = RouterExploit(target)
        router_exploit.scan_ports()
        router_exploit.check_telnet()
        
    else:
        print("[!] Geçersiz seçim.")

if __name__ == "__main__":
    main()
