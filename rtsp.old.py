import socket
import re
import time

IP = "192.168.1.1"
PORT = 7070
PATH = f"rtsp://{IP}:{PORT}/webcam"

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("0.0.0.0", 5000))
# s_rtp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# s_rtpc = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.settimeout(10)
# s_rtp.bind(("0.0.0.0", 4702))
# s_rtpc.bind(("0.0.0.0", 4703))
s.connect((IP, PORT))

print("Conectou!")
req = (
    f"DESCRIBE {PATH} RTSP/1.0\r\n"
    #"Accept: application/sdp\r\n"
    "CSeq: 1\r\n"
    "User-Agent: Lavf56.40.101\r\n"
    "\r\n"
)
s.sendall(req.encode())
res = s.recv(4096)
print (res)


req = (
    f"SETUP {PATH}/track0 RTSP/1.0\r\n"
    "CSeq: 2\r\n"
    "Title: Stream\r\n"
    "Transport: RTP/AVP/UDP;unicast;client_port=5000-5001;\r\n"
    "User-Agent: Lavf56.40.101\r\n"
    "\r\n"
)
s.sendall(req.encode())
print("Sessão criada!")

res = s.recv(4096)
print (res)
sessao = re.search(r"Session: ([0-9A-Z]+)", res.decode("utf-8")).group(1)


# s_rtp.accept()
# s_rtpc.accept()

req = (
    f"PLAY {PATH} RTSP/1.0\r\n"
    "CSeq: 3\r\n"
    f"Session: {sessao}\r\n"
    "\r\n"
)
s.sendall(req.encode())
print("Foi")

res = s.recv(4096)
print(res)

req = (
    f"TEARDOWN {PATH}/track0 RTSP/1.0\r\n"
    "CSeq: 4\r\n"
    f"Session: {sessao}\r\n"
    "\r\n"
)
s.sendall(req.encode())
res = s.recv(4096)
print(res)


while True:
    # addr, res = s_rtp.recvfrom(4096)
    # print (res)

    # addr, res = s_rtpc.recvfrom(4096)
    # print (res)


    res = s.recv(4096)
    print(res)
    time.sleep(0.5)

s.close()