# import base64
import socket
from time import sleep

SERVER_ADDR = "20.197.49.234"
SERVER_PORT = 25
EMAIL_SUBJECT = "hiiii"
EMAIL_CONTENT = "ARAZIM"
DEST_MAIL = "bob@araz.im"
SOURCE_MAIL = "alice@araz.im"


def send_email(
    sock: socket.socket,
    subj: str = EMAIL_SUBJECT,
    content: str = EMAIL_CONTENT,
    source_mail: str = SOURCE_MAIL,
    dest_mail: str = DEST_MAIL,
) -> None:
    message = [
        "EHLO araz.im",
        # "HELP araz.im",
        # "AUTH PLAIN AGZydXN0YUBnbXguY29tAFBhc3N3b3JkMSE=",
        f"MAIL FROM:<{source_mail}>",
        f"RCPT TO:{dest_mail}",
        "DATA",
        f"Subject: {subj}",
        "",
        content,
        ".",
        "QUIT",
    ]
    for line in message:
        # print((line + "\r\n").encode("ascii")[:-1])
        msg = (line + "\r\n").encode()
        # msg = b"".join(
        #     [base64.standard_b64encode((line).encode()), bytes.fromhex("0d0a")]
        # )
        sock.send(msg)
        sleep(0.01)
        # sock.send(msg)


def run_client(server_ip: str = SERVER_ADDR, server_port: int = SERVER_PORT) -> None:
    sock = socket.socket()
    print("connecting...")
    sock.connect((server_ip, server_port))
    print("connected successfully.")
    send_email(sock)
    # sock.sendall(b"EHLO hhh\r\n")
    print("email sent.")
    sock.close()


if __name__ == "__main__":
    run_client()
