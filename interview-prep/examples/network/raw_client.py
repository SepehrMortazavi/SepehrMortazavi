import socket, ssl, sys

request = (
    "GET /parts/P-100 HTTP/1.1\r\n"
    "Host: localhost\r\n"
    "X-API-Key: secret-key-of-B\r\n"
    "Connection: close\r\n"
    "\r\n"
)

def plain():
    s = socket.create_connection(("127.0.0.1", 8000))      # TCP handshake happens here
    print("local", s.getsockname(), "-> remote", s.getpeername())
    s.sendall(request.encode("ascii"))                       # HTTP text -> bytes -> TCP
    data = b""
    while chunk := s.recv(4096):
        data += chunk
    s.close()
    print(data.decode())

def tls():
    ctx = ssl.create_default_context(cafile="cert.pem")     # trust our self-signed CA
    raw = socket.create_connection(("127.0.0.1", 8443))      # 1) TCP handshake
    s = ctx.wrap_socket(raw, server_hostname="localhost")    # 2) TLS handshake
    print("TLS version:", s.version(), "| cipher:", s.cipher()[0])
    print("server cert subject:", s.getpeercert()["subject"])
    s.sendall(request.encode("ascii"))                       # 3) HTTP inside TLS
    data = b""
    while chunk := s.recv(4096):
        data += chunk
    print(data.decode().split("\r\n")[0], "...", data.decode().split("\r\n\r\n")[1])

plain() if sys.argv[1] == "plain" else tls()
