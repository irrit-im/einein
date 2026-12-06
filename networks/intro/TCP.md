chapter 6

### Ex 6.17 (p203)
- --> SYN, seq=222, ack=0
- <-- SYN, ACK, seq=333, ack=223
- --> ACK, seq=223, ack=334

### Ex 6.19 (p209)
python file attached

### Ex 6.20 (p212)
seq=568, ack=141(129+12), data=...

# Extra Questions
1. UDP doesn't have verification that packets reached their destination and in the right order - This is something that TCP adds by using seq and ack, and retransmitting lost packets. On the other hand, because TCP has higher overhead, it's much slower. We'll prefer UDP when speed is more important than data integrity (streaming for example), and favor TCP when when data integrity is more important (e.g. file transter, websites, texts, and so on).

2. Seq is the packet sequence number (used by the receiver to piece together the packets in correct packet order)  and ack represents the next packet that has to be sent (packet confirmation).

3. Opens a TCP connection.

4. Maybe I missed it but I didn't find an `-e` option (error + doesn't exist in the man page).

# Known Ports
* SNMP - Simple Network Managment Protocol
* DNS
* QOTD - sends a qoute when it recieves a packet (if TCP, the closes the connection immediatly). all data is ignored
* 