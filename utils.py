import threading

def print_thread(msg):
    print (f"[{threading.current_thread().name}] {msg}")

def xor_bytes (barray: bytearray):
    x = 0
    for b in barray:
        x ^= b
    return x
