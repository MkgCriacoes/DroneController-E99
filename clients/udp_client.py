import socket

import constantes

class UDP_Client:
    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.settimeout(10)
        self.sock.bind(("192.168.1.100", constantes.PORT.UDP))
    
    def send (self, buffer: bytes):
        return self.sock.sendto(bytearray(buffer), constantes.DRONE.UDP.ADDRESS)
    
    def recv(self, bufsize: int, flags: int=0):
        return self.sock.recv(bufsize, flags)

    def recvfrom(self, bufsize: int, flags: int=0):
        return self.sock.recvfrom(bufsize, flags)

    def close(self):
        self.sock.close()