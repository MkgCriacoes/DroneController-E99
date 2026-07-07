import threading
import socket
import time
import constantes
import cv2
from rtsp_client import RTSP_Client
import utils
import os

os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"

def video_thread ():
    cap = cv2.VideoCapture(constantes.DRONE.VIDEO_PATH)
    # if not cap.IsOpened():
    #     utils.print_thread("Erro ao abrir o stream")
    # else:
    while True:
        ret, frame = cap.read()

        if not ret:
            utils.print_thread("Ainda não está pronto...")
            break
        cv2.imshow("RTSP Stream", frame)
    cap.release()
    cv2.destroyAllWindows()

is_running = True

s_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s_udp.settimeout(10)
s_udp.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s_udp.bind(("192.168.1.100", constantes.PORT.UDP))

def f_heartbeat():
    while is_running:
        s_udp.sendto(bytearray([0x1, 0x1]), constantes.DRONE.UDP.ADDRESS)
        
        res, addr = s_udp.recvfrom(4096)
        utils.print_thread (f"{addr} - {res.hex(' ')}")

        time.sleep(2)

def f_rtsp_listen (self):
    while is_running:
        if not self.is_connected:
            continue

        addr, res = self.sock.recvfrom(4096)
        utils.print_thread(res)
        time.sleep(2)

rtsp_cli = RTSP_Client()

t_heartbeat = threading.Thread(name="HEARTBEAT", target=f_heartbeat, daemon=False)
t_heartbeat.start()

t_rtsp = threading.Thread(name="RTSP", target=f_rtsp_listen, daemon=True)
# t_rtsp.start()

while is_running:
    try:
        i = input("Envie um comando...")
        if i == "exit":
            is_running = False
            break
        elif i == "cam1":
            s_udp.sendto(bytearray([0x06, 0xA1]), constantes.DRONE.UDP.ADDRESS)
            rtsp_cli.send_start_command()
        elif i == "cam2":
            s_udp.sendto(bytearray([0x06, 0x02]), constantes.DRONE.UDP.ADDRESS)
            time.sleep(0.2)
            rtsp_cli.send_start_command()
            # video_thread()
        elif i == "rcam":
            for a in range (3, 256):
                print(a.to_bytes())
                s_udp.sendto(bytearray([0x06, a.to_bytes()]), constantes.DRONE.UDP.ADDRESS)
                time.sleep(0.2)
                rtsp_cli.send_start_command()
                time.sleep(10)
        elif i == "con":
            s_udp.sendto(bytearray([0x03, 0x66, 0x80, 0x80, 0x80, 0x80, 0x0, 0x0, 0x99]), constantes.DRONE.UDP.ADDRESS)
        elif i == "subir":
            for a in range (0, 6):
                b = bytearray([0x03, 0x66, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x99])
                print(f"subindo... {a}")
                s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                time.sleep(0.2)
                b[a+2] = 0x90
                print(b.hex(" "))
                s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                time.sleep(5)
        elif i == "t1":
            b = bytearray([0x03, 0x66, 0xb5, 0xb5, 0xB5, 0xB5, 0x0, 0x0, 0x80])
            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
        elif i == "t2":
            b = bytearray([0x03, 0x66, 0xb5, 0x80, 0xb5, 0x80, 0x0, 0x0, 0x80])
            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
        elif i == "t4":
            b = bytearray([0x03, 0x66, 0x00, 0x00, 0x0, 0xcc, 0x0, 0x0, 0x99])
            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
        elif i == "t3":
            for v in range(0x80,200,4):
                pkt = bytearray([
                    0x03,
                    0x66,
                    0x80,
                    0x80,
                    v,
                    v,
                    0,
                    0,
                    0x99
                ])

                s_udp.sendto(pkt, constantes.DRONE.UDP.ADDRESS)
                time.sleep(0.05)
        elif i == "t5":
            for a in range (0, 256):
                print(a)
                b = bytearray([0x03, 0x66, 0xb5, 0x80, 0x80, 0x80, 0x00, 0x00, a])
                s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                time.sleep(1)

                b = bytearray([0x03, 0x66, 0x80, 0x80, 0x80, 0x80, 0x00, 0x00, a])
                s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                time.sleep(2)
        elif i == "t6":
            b = bytearray([0x03, 0x66, 0x80, 0x80, 0x80, 0x80, 0x00, 0x00, 0x99])
            for b2 in [0x80,0xA0,0xC0,0xE0]:
                for b3 in [0x80,0xA0,0xC0,0xE0]:
                    for b4 in [0x80,0xA0,0xC0,0xE0]:
                        for b5 in [0x80,0xA0,0xC0,0xE0]:
                            b[2] = b2
                            b[3] = b3
                            b[4] = b4
                            b[5] = b5
                            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                            print(b.hex(" "))
                            time.sleep(2)

                            for a in range(2, 5):
                                b[a] = 0x00
                            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
                            time.sleep(0.5)

        elif i == "d":
            b = bytearray([0x03, 0x66, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x99])
            s_udp.sendto(b, constantes.DRONE.UDP.ADDRESS)
        else:
            try:
                s_udp.sendto(bytes.fromhex(i), constantes.DRONE.UDP.ADDRESS)
            except Exception as e:
                print(e)
    except KeyboardInterrupt:
        is_running = False
        break
    except Exception as e:
        print(e)

rtsp_cli.close()
s_udp.close()