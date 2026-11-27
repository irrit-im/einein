## 4.18 (p.129)
#### test:
* $ipconfig /flushdns
* nslookup www.google.co.il

#### inside the udp packet:
request:
* transaction id: 2 bytes
* flags: 2 bytes
* questions: 2 bytes
* [3 ...RRs]: 2 bytes
* queries:  
    * name = chrome.cloudflare-dns.com
    * type: 2 bytes = 0x0001
    * class:  2 bytes = 0x0001

things that change between responses:
* id
* adress

packet:
[id: aa d9] 81 80 00 01
00 02 00 00 00 00 06 63 68 72 6f 6d 65 0e 63 6c
6f 75 64 66 6c 61 72 65 2d 64 6e 73 03 63 6f 6d
00 00 01 00 01 c0 0c 00 01 00 01 00 00 00 da 00
04 [address: ac 40 29 03]
