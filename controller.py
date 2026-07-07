import time
import datetime
import threading

from clients import UDP_Client
import constantes
import utils

import pygame

is_running = True
pygame.init()
screen = pygame.display.set_mode((800, 600))

udp_cli = UDP_Client()
cmd_ctrl = constantes.CMD.CTRL
evnt = threading.Event()

def f_conn_drone():
    udp_cli.send(constantes.CMD.HEARTBEAT)
    last_heartbeat = datetime.datetime.now()

    while is_running:
        if last_heartbeat < datetime.datetime.now() - datetime.timedelta(seconds=1):
            udp_cli.send(constantes.CMD.HEARTBEAT)
            last_heartbeat = datetime.datetime.now()
        
        cmd_ctrl[8] = sum(cmd_ctrl[2:5])//4

        udp_cli.send(cmd_ctrl)
        utils.print_thread(f"Enviado: {cmd_ctrl.hex(' ')}")
        
        res, addr = udp_cli.recvfrom(4096)
        utils.print_thread (f"{addr} - {res.hex(' ')}")

        time.sleep(0.02)

thread_drone = threading.Thread(target=f_conn_drone, name="Thread_Drone", daemon=True)
thread_drone.start()

# x = 0
pitch = 0x80
throttle = 0x80
roll = 0x80
yaw = 0x80
while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
            break

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            # print("Subir")
            throttle = 0xb5
            # 4 e 5
        elif keys[pygame.K_s]:
            throttle = 0x40
        else:
            throttle = 0x80

        if keys[pygame.K_a]:
            yaw = 0xb5
        elif keys[pygame.K_d]:
            yaw = 0x40
        else:
            yaw = 0x80
        
        if keys[pygame.K_LEFT]:
            roll = 0x40
            # cmd_ctrl[2] = 0x60
            # cmd_ctrl[5] = 0x60
        elif keys[pygame.K_RIGHT]:
            roll = 0xb5
            # cmd_ctrl[2] = 0xb5
            # cmd_ctrl[5] = 0xb5
        else:
            roll = 0x80
            # cmd_ctrl[2] = 0x80
            # cmd_ctrl[5] = 0x80

        if keys[pygame.K_UP]:
            pitch = 0xb5
            # cmd_ctrl[3] = 0xb5
            # cmd_ctrl[5] = 0xb5
        elif keys[pygame.K_DOWN]:
            pitch = 0x40
            # cmd_ctrl[3] = 0x60
            # cmd_ctrl[5] = 0x60
        else:
            pitch = 0x80

        cmd_ctrl[2] = roll
        cmd_ctrl[3] = pitch
        cmd_ctrl[4] = throttle
        cmd_ctrl[5] = (roll ^ pitch ^ throttle) + (yaw - 0x80)
udp_cli.close()