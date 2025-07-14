import socket  # noqa: F401
import threading

def send_me_through_a_thread(connection, msg):
    while True:
        
        data = connection.recv(1024)  # Simulate some processing
        if data == b"":
            break
        connection.sendall(msg)

def main():
    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    
    
    while True:
        connection, address = server_socket.accept() # wait for client
        threading.Thread(target=send_me_through_a_thread, args=(connection, b"+PONG\r\n")).start()
        


if __name__ == "__main__":
    main()
