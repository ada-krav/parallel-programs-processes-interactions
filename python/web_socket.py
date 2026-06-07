import multiprocessing
import random
import socket
import time


HOST = "localhost"
PORT = 5000


def client_task():

    number = random.randint(1, 1000)

    print(f"Generated number: {number}")

    start = time.perf_counter()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        s.sendall(f"{number}\n".encode())

        returned = s.recv(1024).decode().strip()

    end = time.perf_counter()

    print(f"Returned number: {returned}")

    print(f"Round trip time: {(end - start) * 1000:.3f} ms")


if __name__ == "__main__":
    process = multiprocessing.Process(target=client_task)

    process.start()

    process.join()
