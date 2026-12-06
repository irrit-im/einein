import socket


def main():
    # Create a UDP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Bind the socket to the port
    server_address = ("localhost", 8821)
    print(f"Starting up UDP server on {server_address[0]} port {server_address[1]}")
    server_socket.bind(server_address)

    try:
        while True:
            print("\nWaiting to receive message...")
            data, client_address = server_socket.recvfrom(4096)

            print(f"Received {len(data)} bytes from {client_address}")
            print(f"Message: {data.decode()}")

            if data:
                # Echo back the received data to the client
                sent = server_socket.sendto(data, client_address)
                print(f"Sent {sent} bytes back to {client_address}")

    except KeyboardInterrupt:
        print("\nShutting down server...")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
