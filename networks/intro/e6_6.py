import socket
from sys import argv

if __name__ == "__main__":
    msg = argv[1]
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    my_socket.sendto(msg.encode(), ("127.0.0.1", 8821))
    data, remote_address = my_socket.recvfrom(1024)
    print("The server sent: " + data.decode())
    my_socket.close()
