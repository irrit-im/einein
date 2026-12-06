# page 183
from sys import argv

from scapy.all import *


def get_ip_from_response(dns_response: packet) -> str:
    for ans in dns_response[DNS].an:
        if ans.type == 1:  # type A
            return ans.rdata
    raise ValueError("packet doesn't contain a valid A dns response")


DNS_SERVER = "8.8.8.8"
SRC_PORT = 2323
if __name__ == "__main__":
    domain = argv[1]
    dns_query = (
        IP(dst=DNS_SERVER)
        / UDP(sport=2460, dport=53)
        / DNS(qdcount=1, rd=1)
        / DNSQR(qname=domain)
    )
    dns_response = sr1(dns_query)

    print(f"the server's IP is: {get_ip_from_response(dns_response)}")
