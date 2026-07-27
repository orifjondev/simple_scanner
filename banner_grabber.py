#!/usr/bin/python
import socket
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import threading

parser = argparse.ArgumentParser(description="Banner olish uchun tool")
parser.add_argument("-t","--target", required=True, help="Nishon IP manzili")
parser.add_argument("-p","--port", required=False, help="tekshirish uchun portlar")
args = parser.parse_args()

target=args.target

if args.port:
	ports = [int(p) for p in args.port.split(',')]
else:
	ports=range(1,65536)
closed_ports=0

def banner_grab(host,port):
		client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		client.settimeout(2)
		global closed_ports
		lock = threading.Lock()
		try:
			client.connect((host,port))
			try:
				banner=client.recv(4096)
			except socket.timeout:
				banner =b''
			if not banner:
				try:
					print(f"{port}-portdan banner kelmadi, xabar yuboramiz")
					client.send(b"GET / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n")
					banner = client.recv(4096)
				except socket.timeout:
					banner = b"Baribir javob yo'q"
			print(f"{port} : {banner.decode(errors='ignore')[:200]}")
		except socket.timeout:
			banner = f"{port}: (Javob yo'q)"
			print(banner)
		except ConnectionRefusedError:
			with lock:
				closed_ports+=1
		except Exception as e:
			print(f"Kutilmagan xatolik: {e}")
		finally:
			client.close()


if __name__ == "__main__":
	with ThreadPoolExecutor(max_workers=100) as executor:
		grabber = partial(banner_grab, target)
		executor.map(grabber, ports)

print(f"Closed ports: {closed_ports}")
