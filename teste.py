
import socket
import time
import threading

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
#s.connect (("192.168.1.1", 7070))

def t_rtpc ():
	s_rtpc = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
	s_rtpc.bind(("0.0.0.0", 5001))

	print ("Esperando RTPC")
	while True:
		addr, r = s_rtpc.recvfrom(4096)
		print(addr, r)
		time.sleep(1)

threading.Thread(target=t_rtpc).start()

conn = ("192.168.1.1", 7099)

print("conectou")
#s.sendto(bytes([6, 1]), conn)
#r = s.recv(4096)
#print(r)

# s.sendto(bytes([1, 1]), conn)
# r = s.recv(4096)
# print(r)

# s.sendto(bytes([6, 1]), conn)
# r = s.recv(4096)
# print(r)


s.sendto(bytearray([0x1, 0x1]), conn)
s.sendto(bytearray([0x6, 0x1]), conn)


while True:
	#s.sendto(bytes([1,1]), conn)
	addr, r = s.recvfrom(4096)
	print(addr, r)
	#s.send(bytes([1, 1]))

	# print("Enviando Heartbeat")
	time.sleep(1)

#while True:
#data = s.recv(4096)
	
#if not data:
#	print("fechou")
#	#break
#print (len(data), data.hex(" "))
