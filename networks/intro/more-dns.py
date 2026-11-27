import socket

DNS_SERVER_IP = "0.0.0.0"
DNS_SERVER_PORT = 53
DEFAULT_BUFFER_SIZE = 1024


DEST_IP = "212.143.70.40"


def convert_ip_to_bytes(ip: str = DEST_IP) -> bytes:
    # converted = bytes([int(hex(int(x)), 16) for x in ip.split(".")])
    converted = b"\xd4\x8f\x46\x28"  # TODO: update this
    return converted


def dns_handler(data, addr) -> None:

    print(data[30:32] == b"\x00\x01", data[30:32])
    if data[12:29] == b"\x03www\x06google\x02co\x02il" and data[30:32] == b"\x00\x01":
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(("127.0.0.1", 53))
        sock.connect(addr)
        id = data[0:2]  # 2 bytes
        address = convert_ip_to_bytes()
        message = b"\x81\x80\x00\x01\x00\x01\x00\x00\x00\x00\x03\x77\x77\x77\x06\x67\x6f\x6f\x67\x6c\x65\x02\x63\x6f\x02\x69\x6c\x00\x00\x01\x00\x01\xc0\x0c\x00\x01\x00\x01\x00\x00\x01\x17\x00\x04"
        sock.sendto(b"".join([id, message, address]), addr)


def dns_udp_server(ip, port):
    """
    Starts a UDP server on a given IP:PORT, and calls
    dns_handler(data, client_address)
    prototyped function on any client request data.
    """
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((ip, port))
    print("Server started successfully! Waiting for data..")
    while True:
        try:
            data, addr = server_socket.recvfrom(DEFAULT_BUFFER_SIZE)
            dns_handler(data, addr)
        except Exception as ex:
            print("Client exception! %s" % (str(ex),))


def main():
    """
    Main execution point of the program
    """
    print("Starting UDP server..")
    dns_udp_server(DNS_SERVER_IP, DNS_SERVER_PORT)


if __name__ == "__main__":
    main()
