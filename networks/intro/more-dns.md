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

#### from wireshark
request:
[id] 01 00 00 01
   00 00 00 00 00 00 [address: 03 77 77 77 06 67 6f 6f 67 6c
   65 02 63 6f 02 69 6c 00] 00 01 00 01

response:
[id] 81 80 00 01
   00 01 00 00 00 00 03 77 77 77 06 67 6f 6f 67 6c
   65 02 63 6f 02 69 6c 00 00 01 00 01 c0 0c 00 01
   00 01 00 00 01 17 00 04 [response address: 8e fa 4b 83]

#### my code:
incoming:  b'\x00\x05\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x03www\x06google\x02co\x02il\x00\x00\x1c\x00\x01' 
sent:  b'\x00\x05\x01\x00   \x81\x80\x00\x01\x00\x01\x00\x00\x00\x00\x03www\x06google\x02co\x02il\x00\x00\x01\x00\x01\xc0\x0c\x00\x01\x00\x01\x00\x00\x01\x17\x00\x04\x11\x11\x11\xa0'

###### my resp:
0000   02 00 00 00 45 00 00 50 30 fc 00 00 80 11 0b 9f
0010   7f 00 00 01 7f 00 00 01 d1 63 d1 62 00 3c 71 36
payload:
0020   00 04 01 00 81 80 00 01 00 01 00 00 00 00 03 77
0030   77 77 06 67 6f 6f 67 6c 65 02 63 6f 02 69 6c 00
0040   00 01 00 01 c0 0c 00 01 00 01 00 00 01 17 00 04
0050   d4 8f 46 28


###### an actual resp:
0000   2c 33 58 be ca 85 d0 cf 0e 50 94 47 08 00 45 00
0010   00 4e 4d 22 40 00 3c 11 2d 53 01 01 01 01 c0 a8
0020   01 80 00 35 c5 6b 00 3a c9 72
payload:
00 04 81 80 00 01
0030   00 01 00 00 00 00 03 77 77 77 06 67 6f 6f 67 6c
0040   65 02 63 6f 02 69 6c 00 00 01 00 01 c0 0c 00 01
0050   00 01 00 00 01 17 00 04 8e fa 4b 83

### Y wrong?

* not sending to the right address
    * checked
* not sending the right data
* not using socket correctly
    
* system something is blocking me
    * support: i don't see the requests on wireshark (oof)
        * turns out this is because it does not pass through the physical interface bla bla loopback bla bla select the adapter for loopback on wireshark wohoo solved.
    

### some notes to self:
right now the code only answers A type responses. nclookup does not recognize them as responses although wireshark does. maybe it has to do with ignoring AAAA requests (or any other reason).