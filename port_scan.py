import socket
import sys
import time
import threading

# Usage message
usage = "python port_scan.py <TARGET_IP> <START_PORT> <END_PORT>"


if len(sys.argv) != 4:
    print("Usage: " + usage)
    sys.exit()

try:
    target = socket.gethostbyname(sys.argv[1])
except socket.gaierror:
    print("Name resolution error")
    sys.exit()

start_port = int(sys.argv[2])
end_port = int(sys.argv[3])

print("-" * 70)
print("Scanning target: " + target)
print("Scanning started at: " + str(time.strftime("%H:%M:%S")))
print("-" * 70)

start_time = time.time()

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1) 
    
    try:
        result = s.connect((target, port))
        print(f"Port {port} is OPEN")
    except:
        pass
    finally:
        s.close()

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    thread.start()

