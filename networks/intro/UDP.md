chapter 6, p156-184

# Ex 6.3 (p167)
Found that HTTP operates over TCP.

# Ex 6.7
There was a very small time difference (less than 1/10000 sec) (i didn't have a remote laptop to run this on D: )


# Extra Questions
1. UDP Packet:
    * Header:
        * src port: 2 bytes
        * dst port: 2 bytes
        * length (header+data): 2 bytes
        * checksum: 2 bytes
        * payload (aka data)

2. The main addition is ports - it's critical because otherwise there is no way to specify  which program the data is aimed for.

3. DNS, video/voice streaming (because speed is more important than accuracy)

4. a number that can be used to check if the data was passed correctly - it is calculated first by the sender, then recalculated by the receiver and compared to the og value. It does not add much for security, but I guess I can try to think up a few places where it might matter: the checksum uses a known formula (so that anyone can verify packets), but this also means that if you fake a packet it won't stop you from faking the checksum as well (unless someone uses a custom formula, but there are probably way better ways to secure stuff). 