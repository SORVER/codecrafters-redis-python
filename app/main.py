import socket  # noqa: F401
import threading

BUF_SIZE = 1024

def send_me_through_a_thread(connection, msg):
    while True:
        
        data = connection.recv(BUF_SIZE)  
        if data == b"": # it means the client has closed the connection
            break
        connection.sendall(msg)

def main():
    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    
    
    while True:
        connection, address = server_socket.accept() # wait for client
        
        """
        multi-threading is used here to handle multiple clients
        """
        threading.Thread(target=send_me_through_a_thread, args=(connection, b"+PONG\r\n")).start()
        


if __name__ == "__main__":
    main()
