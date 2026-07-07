import socket
import constantes
import re

import utils

class RTSP_Client ():
    def __init__(self):
        self.sock = None
        self.seq = 1
        self.sessao = ""
        self.is_connected = False

    def send(self, req: list):
        req += [f"CSeq: {self.seq}", "\r\n"]
        req = "\r\n".join(req)

        self.sock.sendall(req.encode())
        res = self.sock.recv(4096)
        utils.print_thread (f"{res}")

        self.seq += 1

        return res

    def send_method (self, method: str, req: list=[]):
        req = [f"{method.upper()} {constantes.DRONE.VIDEO_PATH} RTSP/1.0"] + req
        return self.send(req)
    
    def setup (self):
        req = [
            f"SETUP {constantes.DRONE.VIDEO_PATH}/track0 RTSP/1.0",
            f"Transport: RTP/AVP/UDP;unicast;client_port={constantes.PORT.UDP}-{constantes.PORT.RTSP};"
        ]
        return self.send(req)
    
    def connect(self):
        if not self.is_connected:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            # self.sock.settimeout(10)
            self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.sock.bind(("192.168.1.100", constantes.PORT.RTSP))
            self.sock.connect(constantes.DRONE.RTSP.ADDRESS)
            self.is_connected = True
    
    def close(self):
        if self.is_connected:
            self.sock.close()
            # self.sock = None
            self.is_connected = False

    def send_start_command(self):
        self.connect()
        if self.sessao:
            self.send_method("pause", [f"Session: {self.sessao}"])

        self.send_method("options")
        
        # time.sleep(2)

        self.send_method("describe")

        res = self.setup()
        self.sessao = re.search(r"Session: ([0-9A-Z]+)", res.decode("utf-8")).group(1)

        self.send_method("play", [f"Session: {self.sessao}"])
        # self.close()
