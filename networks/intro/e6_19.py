"""test all ports for TCP in a given server"""

from sys import argv

from scapy.all import *

PORT_RANGE_START = 20
PORT_RANGE_STOP = 1024
PACKET_TIMEOUT = 2
DEFAULT_DEST_IP = "localhost"


def check_port(port: int, ip: str, timeout: int = PACKET_TIMEOUT) -> bool:
    syn_segment = TCP(dport=port, seq=123, flags="S")
    syn_packet = IP(dst=ip) / syn_segment
    syn_ack_packet = sr1(syn_packet, timeout=timeout, verbose=0)
    if not syn_ack_packet:
        return False
    else:
        # return True
        return "R" not in syn_ack_packet[TCP].flags


def port_scan(
    ip: str = DEFAULT_DEST_IP,
    ports: Iterable = range(PORT_RANGE_START, PORT_RANGE_STOP + 1),
) -> list[int]:
    return [port for port in ports if check_port(port, ip)]


if __name__ == "__main__":
    dest_ip = argv[1] if len(argv) > 1 else DEFAULT_DEST_IP
    print(port_scan(dest_ip, [80, 50, 10, 200]))
