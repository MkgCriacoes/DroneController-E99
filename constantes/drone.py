import typing

class Protocol:
    PORT = 7070
    ADDRESS: typing.Tuple[str, int]

    def __init__(self, ip: str, port: int):
        self.ADDRESS = (ip, port)
        self.PORT = port

class DRONE:
    IP = "192.168.1.1"

    RTSP = Protocol(IP, 7070)
    UDP = Protocol(IP, 7099)
    
    VIDEO_PATH = f"rtsp://{IP}:{RTSP.PORT}/webcam"
