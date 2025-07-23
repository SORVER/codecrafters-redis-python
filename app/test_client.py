import socket

payload = b"*2\r\n$4\r\nECHO\r\n$3\r\nhey\r\n"

with socket.create_connection(("localhost", 6379)) as s:
    s.sendall(payload)
    response = s.recv(1024)
    print("Server response:", response.decode())
