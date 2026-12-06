# page 183
from sys import argv

from scapy.all import *

DNS_SERVER = "8.8.8.8"
ECHO_SERVER = ""
QOTD_SERVER = "um.imstillthinking.net"
SSH_SERVER = ""
TIME_SERVER = ""

# in scapy
RTP_SERVER = ""
RIP_SERVER = ""
# MGCP
# ICMP

DNS_PORT = 53
ECHO_PORT = 7
QOTD_PORT = 17
SSH_PORT = 22
TIME_PORT = 37


def get_ip_from_response(dns_response: packet) -> str:
    for ans in dns_response[DNS].an:
        if ans.type == 1:  # type A
            return ans.rdata
    raise ValueError("packet doesn't contain a valid A-type dns response")


def dns(queried_domain: str, dns_server: str = DNS_SERVER, print_response=True) -> str:
    """sends a dns query and returns the ipv4 address. operates on port 53"""
    dns_query = (
        IP(dst=dns_server)
        / UDP(sport=2460, dport=53)
        / DNS(qdcount=1, rd=1)
        / DNSQR(qname=queried_domain)
    )
    dns_response = sr1(dns_query)

    ans = get_ip_from_response(dns_response)
    if print_response:
        print(f"{queried_domain}'s IP is: {ans}")
    return ans


def echo_protocol(
    server_ip: str = ECHO_SERVER, data: str = "MEOW", print_response=True
) -> str:
    """port 7 - echo"""
    return ""


def ssh(server_ip: str = SSH_SERVER) -> None:
    """port 22"""
    pass


def time_protocol(server_ip: str = TIME_SERVER) -> str:
    """returns time"""
    return ""


if __name__ == "__main__":
    dns(QOTD_SERVER)
