import socket

host = input("Enter a website or IP address: ")
ports = [80, 443, 22]

for port in ports:
try:
s = socket.socket()
s.settimeout(1)
s.connect((host, port))
print(f"Port {port} is open")
s.close()
except:
print(f"Port {port} is closed"
