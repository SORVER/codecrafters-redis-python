import socket  # noqa: F401
import threading

BUF_SIZE = 1024

def send_me_through_a_thread(connection, msg):
    #make a map of strings it's like a dictionary
    # to handle commands like ECHO, PING, etc.
    # this is a simple implementation of a Redis-like server
    # that can handle ECHO and PING commands

    dict_db = {}

    while True:

        
        data = connection.recv(BUF_SIZE)
        
        # handle break
        if not data:
            break

        commands = data.decode().strip().split("\r\n")
 

        args = []


        
        if(commands[0][0] == "*"):
            
            num_commands = int(commands[0][1:])
            add_some = 0
            for i in range(1, num_commands +1):
                    
                    
                if commands[i+add_some][0] == "$":
                    
                    length = int(commands[i +add_some][1:])
                    args.append(commands[i + 1+add_some])
                    add_some+=1

                  


        
        for i in range(0, len(args)):

            if args[i].upper() == "ECHO":
               
                connection.sendall(f"+{args[i+1]}\r\n".encode())
                i+=1


            if args[i].upper() == "PING":

                connection.sendall(msg)
            if args[i].upper() == "SET":
                dict_db[args[i+1]] = args[i+2]
                i+=2
                
                connection.sendall(b"+OK\r\n")
            if args[i].upper() == "GET":
                if args[i+1] in dict_db:
                    connection.sendall(f"${len(dict_db[args[i+1]])}\r\n{dict_db[args[i+1]]}\r\n".encode())
                else:
                    connection.sendall(b"$-1\r\n")
                i+=1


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
