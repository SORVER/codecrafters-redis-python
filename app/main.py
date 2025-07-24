import sys
import socket  # noqa: F401
import threading
from datetime import datetime, timedelta


BUF_SIZE = 1024
dict_db = {}
config_db = {}
def send_me_through_a_thread(connection, msg):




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
                
                if len(args) > i + 3 and args[i+3].upper() == "PX":
                    dict_db[args[i+1]] = [args[i+2], datetime.now(), int(args[i+4])]

                    i+=1
                else:
                    dict_db[args[i+1]] = [args[i+2], datetime.now(), None]
                i+=2
                
                connection.sendall(b"+OK\r\n")
            if args[i].upper() == "GET":
                # Iwant to make it now <= dic[][-1] + 100
                if args[i+1] in dict_db:
                    value, time_set, expiry = dict_db[args[i+1]]
                    if expiry is None or time_set + timedelta(milliseconds=expiry) >= datetime.now():
                        connection.sendall(f"${len(value)}\r\n{value}\r\n".encode())
                    else:
                        connection.sendall(b"$-1\r\n")

                i+=1
            if args[i].upper() == "CONFIG":


                if args[i + 1].upper() == "GET":

                    if args[i + 2] == "dir":
                        msg_config = f"*2\r\n$3\r\ndir\r\n${len(config_db['dir'])}\r\n{config_db['dir']}\r\n".encode()
                        connection.sendall(msg_config)
                    elif args[i + 2].upper() == "dbfilename":
                        msg_config = f"*2\r\n$10\r\ndbfilename\r\n${len(config_db['dbfilename'])}\r\n{config_db['dbfilename']}\r\n".encode()
                        connection.sendall(msg_config)
                    i += 2


def main():

    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    
    
    while True:
        connection, address = server_socket.accept() # wait for client
        
        """
        multi-threading is used here to handle multiple clients
        """
        threading.Thread(target=send_me_through_a_thread, args=(connection, b"+PONG\r\n")).start()
        
"""

if __name__ == "__main__":
    match sys.argv:
        case [_, "--dir", dir_path, "--dbfilename", dbdilename]:
            save_to_vault("dir", {"v": dir_path})
            save_to_vault("dbfilename", {"v": dbdilename})
    main()
"""
# ./your_program.sh --dir /tmp/redis-files --dbfilename dump.rdb , i want to use this to set the dir and dbfilename in the config
if __name__ == "__main__":
    match sys.argv:
        case [_, "--dir", dir_path, "--dbfilename", dbfilename]:
            # Save to vault or handle the config as needed
            config_db["dir"] = dir_path
            config_db["dbfilename"] = dbfilename
            
    main()
