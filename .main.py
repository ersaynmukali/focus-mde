import time
from datetime import datetime
import psutil

APPS_TO_BLOCK = ["steam.exe", "Discord.exe", "GTA5_Enhanced.exe", "cs2.exe", "Deadlock.exe","TLauncher.exe","RiotClientServices.exe","Frozen Throne.exe","left4dead2.exe"]

def start_focus(h, m):
    target = datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
    
    while True:
        if datetime.now() >= target:
            break
        
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] in APPS_TO_BLOCK:
                try:
                    proc.kill()
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
        
        time.sleep(5)

if __name__ == "__main__":
    start_focus(19, 0)