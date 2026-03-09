import asyncio
import socket
from typing import List, Optional

class StealthScanner:
    def __init__(self, timeout: float = 0.5):
        self.timeout = timeout
        self.open_ports: List[int] = []

    async def check_port(self, host: str, port: int) -> Optional[str]:
        try:
            conn = asyncio.open_connection(host, port)
            reader, writer = await asyncio.wait_for(conn, timeout=self.timeout)
            
            banner = ""
            try:
                banner_data = await asyncio.wait_for(reader.read(1024), timeout=1.0)
                banner = banner_data.decode().strip()
            except:
                pass
            
            writer.close()
            await writer.wait_closed()
            return banner if banner else "Open (No banner)"
        except:
            return None

    async def scan_range(self, host: str, ports: range):
        tasks = [self.check_port(host, p) for p in ports]
        results = await asyncio.gather(*tasks)
        
        for port, res in zip(ports, results):
            if res is not None:
                print(f"[+] Port {port:5} | {res}")

if __name__ == "__main__":
    scanner = StealthScanner(timeout=0.3)
    target = "127.0.0.1"
    ports_to_scan = range(1, 1024)
    
    print(f"[*] Scanning {target}...")
    asyncio.run(scanner.scan_range(target, ports_to_scan))
