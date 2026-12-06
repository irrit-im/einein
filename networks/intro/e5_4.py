from scapy.all import *


def filter(packet):
    return TCP in packet and RAW in packet and IP.addr == "www.google.com"


def sniff_dnsrr(domain: bytes):
    """sniffs DNS responses for the specific domain, and returns the IP address."""
    packets = sniff(
        1,
        lfilter=lambda packet: DNS in packet
        and DNSRR in packet
        and packet[DNSRR].rrname == domain,
    )
    print(f"retrieved {domain}'s ip")
    return packets[0][DNSRR].rdata


def follow_comm(domain: bytes, num_packets: int = 20) -> PacketList:
    """uses `sniff_dnsrr` to determine the domain's IP (the specific one with whom the computer is communicating) and sniffs communication to/from that IP."""

    ip = sniff_dnsrr(domain)
    packets = sniff(
        num_packets,
        lfilter=lambda packet: IP in packet
        and (packet[IP].src == ip or packet[IP].dst == ip),
    )
    return packets


if __name__ == "__main__":
    print("1: ")
    packet = IP(dst="www.google.com") / "hello"
    packet.show()
    send(packet)
    print("\n2:\nPacket sent. WireShark filter for sniffing: ip contains 'hello'\n")
    print("3: \nCommunication with 'github.com':")
    a = follow_comm(domain=b"github.com.")
    a.summary()
