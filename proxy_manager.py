# proxy_manager.py
import random
from logger import SilentLogger
from config import PROXY_FILE

logger = SilentLogger()

def load_proxies():
    proxies = []
    try:
        with open(PROXY_FILE, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    proxies.append(line)
    except FileNotFoundError:
        logger.warning("proxies.txt bulunamadı. Proxy olmadan çalışılacak.")
    return proxies

def get_proxy():
    proxies = load_proxies()
    if proxies:
        proxy = random.choice(proxies)
        return {"http": proxy, "https": proxy}
    return None
