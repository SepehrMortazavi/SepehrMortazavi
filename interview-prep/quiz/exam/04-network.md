# Networks & Protocols

Protocol definition, TCP/IP layers, TCP vs UDP, handshakes, TLS, encapsulation.

20 questions. Choose an answer, then open "Show answer".

---

### 1. Which three things does a communication protocol define?

- **A.** Syntax (message format), semantics (meaning and required reaction) and timing/sequencing
- **B.** The programming language, the operating system and the hardware of both endpoints of the connection
- **C.** The encryption algorithm, the key length and the certificate authority to be used
- **D.** The database schema, the query language and the transaction isolation level

<details>
<summary>Show answer</summary>

**A.** Syntax (message format), semantics (meaning and required reaction) and timing/sequencing

Format, meaning, order — including what happens on delay, loss or duplication.

<sub>Section: Networks &amp; Protocols · id n1 · Booklet section: 2.2</sub>

</details>

### 2. What is the order of the TCP/IP model layers from top to bottom?

- **A.** Link → Internet → Transport → Application
- **B.** Application → Internet → Transport → Link
- **C.** Application → Transport → Internet → Link
- **D.** Transport → Application → Link → Internet

<details>
<summary>Show answer</summary>

**C.** Application → Transport → Internet → Link

HTTP (application) over TCP (transport) over IP (internet) over Ethernet/Wi-Fi (link).

<sub>Section: Networks &amp; Protocols · id n2 · Booklet section: 2.3</sub>

</details>

### 3. What are the data units called at transport, internet and link layer?

- **A.** Frame, segment, packet
- **B.** Packet, frame, segment
- **C.** Segment, packet, frame
- **D.** Message, message, message

<details>
<summary>Show answer</summary>

**C.** Segment, packet, frame

TCP segment (UDP datagram), IP packet, Ethernet frame.

<sub>Section: Networks &amp; Protocols · id n3 · Booklet section: 2.3</sub>

</details>

### 4. Which address belongs to which layer?

- **A.** Port → application, IP address → transport, MAC address → internet
- **B.** MAC address → transport, port → internet, IP address → link
- **C.** IP address → transport, MAC address → internet, port → link
- **D.** Port → transport, IP address → internet, MAC address → link

<details>
<summary>Show answer</summary>

**D.** Port → transport, IP address → internet, MAC address → link

In our capture: 127.0.0.1 (IP), port 8000 (server) and 60514 (client ephemeral port).

<sub>Section: Networks &amp; Protocols · id n4 · Booklet section: 2.3, 2.4</sub>

</details>

### 5. TCP vs. UDP?

- **A.** TCP is connection-oriented with ordered, reliable delivery and retransmission; UDP is connectionless without these guarantees
- **B.** UDP is connection-oriented with ordered, reliable delivery; TCP is connectionless and may lose or reorder data on the way to the receiver
- **C.** TCP is used inside local networks only; UDP is the protocol for traffic that crosses the public internet
- **D.** TCP encrypts all data by default; UDP sends everything in plain text and therefore needs TLS on top

<details>
<summary>Show answer</summary>

**A.** TCP is connection-oriented with ordered, reliable delivery and retransmission; UDP is connectionless without these guarantees

TCP: HTTP/1.1, HTTP/2, databases. UDP: DNS, live media, QUIC (HTTP/3).

<sub>Section: Networks &amp; Protocols · id n5 · Booklet section: 2.4</sub>

</details>

### 6. What is the order of the TCP three-way handshake?

- **A.** SYN-ACK → SYN → ACK
- **B.** ACK → SYN → FIN
- **C.** FIN → ACK → SYN
- **D.** SYN → SYN-ACK → ACK

<details>
<summary>Show answer</summary>

**D.** SYN → SYN-ACK → ACK

Our capture: [S], [S.], [.] — then data with [P.].

<sub>Section: Networks &amp; Protocols · id n6 · Booklet section: 2.4</sub>

</details>

### 7. Client seq = 3156696805 sends 93 bytes. The server replies ack = 3156696898. What does the ack number mean?

- **A.** It is a random security number
- **B.** The next byte the server expects; all 93 bytes arrived
- **C.** The server received 3,156,696,898 bytes in total
- **D.** The server is asking for retransmission

<details>
<summary>Show answer</summary>

**B.** The next byte the server expects; all 93 bytes arrived

3156696805 + 93 = 3156696898. ACK numbers acknowledge bytes, not packets.

<sub>Section: Networks &amp; Protocols · id n7 · Booklet section: 2.4</sub>

</details>

### 8. Over what does a typical DNS query travel?

- **A.** TCP, port 443
- **B.** TLS, port 8443
- **C.** UDP, port 53
- **D.** HTTP, port 80

<details>
<summary>Show answer</summary>

**C.** UDP, port 53

DNS resolves the host name to an IP address before the TCP connection starts (TCP 53 is used for large responses).

<sub>Section: Networks &amp; Protocols · id n8 · Booklet section: 2.5</sub>

</details>

### 9. What does a TLS 1.3 handshake achieve?

- **A.** Replaces the TCP handshake and assigns a new IP address to the client for the session
- **B.** Authenticates the server via its certificate and agrees on session keys for encryption and integrity, in one round trip
- **C.** Proves which company operates the client and which usage policies it has accepted so far
- **D.** Authenticates the client via its password and compresses the HTTP headers, in two round trips for every new connection it opens

<details>
<summary>Show answer</summary>

**B.** Authenticates the server via its certificate and agrees on session keys for encryption and integrity, in one round trip

ClientHello / ServerHello + Certificate + CertificateVerify + Finished. TCP still runs underneath.

<sub>Section: Networks &amp; Protocols · id n9 · Booklet section: 2.6.2</sub>

</details>

### 10. What does TLS NOT prove?

- **A.** That the server controls the private key belonging to the certificate it presented
- **B.** That third parties on the network cannot read the content of the exchange
- **C.** What role the peer has in a data space and what it is allowed to do with the data
- **D.** That the data has not been modified on its way between client and server

<details>
<summary>Show answer</summary>

**C.** What role the peer has in a data space and what it is allowed to do with the data

TLS proves control of the private key for a domain's certificate (OV and EV certificates also carry a validated organization name). Role and usage rights need e.g. DCP/Verifiable Credentials and ODRL policies.

<sub>Section: Networks &amp; Protocols · id n10 · Booklet section: 2.6.2</sub>

</details>

### 11. What is encapsulation?

- **A.** Each layer compresses the data of the layer above before passing it down
- **B.** Each layer splits the data of the layer above into pieces of equal size
- **C.** Each layer adds its own header in front of the data from the layer above
- **D.** Each layer encrypts the data of the layer above with its own session key

<details>
<summary>Show answer</summary>

**C.** Each layer adds its own header in front of the data from the layer above

HTTP → TLS record → TCP segment → IP packet → Ethernet frame. The receiver removes them in reverse (decapsulation).

<sub>Section: Networks &amp; Protocols · id n11 · Booklet section: 2.3</sub>

</details>

### 12. Which header do routers use to forward a packet?

- **A.** The HTTP Host header (domain name)
- **B.** The TCP header (destination port)
- **C.** The IP header (destination address)
- **D.** The Ethernet header (source MAC address)

<details>
<summary>Show answer</summary>

**C.** The IP header (destination address)

Routers do not see HTTP content, especially not when it is encrypted by TLS.

<sub>Section: Networks &amp; Protocols · id n12 · Booklet section: 2.7, 2.3</sub>

</details>

### 13. In the TLS capture we searched for the API key and 'Bremsscheibe' in the raw packets. Result and reason?

- **A.** Found, because TLS encrypts only headers
- **B.** Found, because loopback traffic is never encrypted
- **C.** 0 matches, because TLS encrypted the HTTP content
- **D.** 0 matches, because the request failed

<details>
<summary>Show answer</summary>

**C.** 0 matches, because TLS encrypted the HTTP content

Without TLS both strings were readable in plain text. With TLS 1.3 (AES-256-GCM) nothing was readable.

<sub>Section: Networks &amp; Protocols · id n13 · Booklet section: 2.6.2</sub>

</details>

### 14. On what does HTTP/3 run?

- **A.** SMTP
- **B.** Raw IP without transport
- **C.** QUIC over UDP
- **D.** TCP with TLS 1.2

<details>
<summary>Show answer</summary>

**C.** QUIC over UDP

HTTP/1.1 and HTTP/2 use TCP; HTTP/3 uses QUIC, which runs over UDP.

<sub>Section: Networks &amp; Protocols · id n14 · Booklet section: 2.4, 2.8</sub>

</details>

### 15. What is the typical MTU of Ethernet?

- **A.** 1500 bytes
- **B.** 64 bytes
- **C.** 1 megabyte
- **D.** 65,535 bytes

<details>
<summary>Show answer</summary>

**A.** 1500 bytes

Larger messages are split by TCP into multiple segments.

<sub>Section: Networks &amp; Protocols · id n15 · Booklet section: 2.3</sub>

</details>

### 16. In tcpdump output, what do the flags [P.] and [F.] mean?

- **A.** [P.] = connection paused by the receiver; [F.] = flow control window is full
- **B.** [P.] = payload is encrypted with TLS; [F.] = final segment of the handshake
- **C.** [P.] = PSH+ACK (data delivered now); [F.] = FIN+ACK (closing the connection)
- **D.** [P.] = packet lost and retransmitted; [F.] = fragment of a larger IP packet

<details>
<summary>Show answer</summary>

**C.** [P.] = PSH+ACK (data delivered now); [F.] = FIN+ACK (closing the connection)

[S] SYN, [S.] SYN-ACK, [.] ACK, [P.] data push, [F.] FIN.

<sub>Section: Networks &amp; Protocols · id n16 · Booklet section: 2.4</sub>

</details>

### 17. At which layer does the Dataspace Protocol (DSP) operate?

- **A.** Link layer: it frames data between network cards
- **B.** Transport layer: it replaces TCP with its own handshake
- **C.** Internet layer: it routes packets between connectors
- **D.** Application layer: JSON-LD messages carried over HTTPS

<details>
<summary>Show answer</summary>

**D.** Application layer: JSON-LD messages carried over HTTPS

DSP messages such as ContractRequestMessage travel as HTTPS request bodies.

<sub>Section: Networks &amp; Protocols · id n17 · Booklet section: 2.2, 3.5</sub>

</details>

### 18. Which pairing of industrial protocol and purpose is correct?

- **A.** OPC UA: name resolution in factory networks; MQTT: time synchronization of industrial controllers
- **B.** OPC UA: file transfer between office computers; MQTT: e-mail delivery between mail servers
- **C.** OPC UA: machine-to-machine communication in industry; MQTT: lightweight publish/subscribe for IoT
- **D.** OPC UA: publish/subscribe messaging for web browsers; MQTT: remote procedure calls between databases

<details>
<summary>Show answer</summary>

**C.** OPC UA: machine-to-machine communication in industry; MQTT: lightweight publish/subscribe for IoT

Relevant to industrial data systems (e.g. Factory-X uses OPC UA and the Asset Administration Shell).

<sub>Section: Networks &amp; Protocols · id n18 · Booklet section: 2.2, 3.3</sub>

</details>

### 19. In our capture the client used port 60514 and the server port 8000. Why is the client port different on every run?

- **A.** It is the process id of the client program, which the operating system reuses as the TCP source port
- **B.** It is derived from the API key in the request, so each client application always gets its own port range
- **C.** It is assigned by the server during the TLS handshake and identifies the session; the server port changes too
- **D.** It is an ephemeral port chosen by the operating system for this connection; only the server port is fixed

<details>
<summary>Show answer</summary>

**D.** It is an ephemeral port chosen by the operating system for this connection; only the server port is fixed

A TCP connection is identified by source IP, source port, destination IP and destination port.

<sub>Section: Networks &amp; Protocols · id n19 · Booklet section: 2.4</sub>

</details>

### 20. In which order does the receiving side process an HTTPS request?

- **A.** Ethernet frame → IP packet → TCP segments reassembled → TLS decrypted → HTTP parsed → application
- **B.** HTTP parsed → TLS decrypted → TCP segments reassembled → IP packet → Ethernet frame → application
- **C.** IP packet → Ethernet frame → TLS decrypted → TCP segments reassembled → application → HTTP parsed
- **D.** TLS decrypted → Ethernet frame → IP packet → HTTP parsed → TCP segments reassembled → application

<details>
<summary>Show answer</summary>

**A.** Ethernet frame → IP packet → TCP segments reassembled → TLS decrypted → HTTP parsed → application

Decapsulation is encapsulation in reverse.

<sub>Section: Networks &amp; Protocols · id n20 · Booklet section: 2.3, 2.7</sub>

</details>
