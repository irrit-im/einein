import socket
import time
from sys import argv
from typing import Callable

if __name__ == "__main__":
    msg = argv[1]
    # UDP
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    start = time.time()
    my_socket.sendto(msg.encode(), ("127.0.0.1", 8821))
    data, remote_address = my_socket.recvfrom(1024)
    end = time.time()
    print("The server sent: " + data.decode(), f"\nit took: {end-start} seconds.")
    my_socket.close()

    # TCP
    my_socket = socket.socket()
    my_socket.connect(("127.0.0.1", 65432))

    start = time.time()
    my_socket.send(msg.encode())
    data = my_socket.recv(1024)
    end = time.time()
    print("The server sent: " + data.decode(), f"\nit took: {end-start} seconds.")
    my_socket.close()
