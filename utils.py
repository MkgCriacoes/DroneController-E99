import threading

def print_thread(msg):
    print (f"[{threading.current_thread().name}] {msg}")