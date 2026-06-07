import multiprocessing
import random
import time
from pathlib import Path

REQUEST_FILE = Path("../shared/request.txt")
RESPONSE_FILE = Path("../shared/response.txt")


def client_task():

    if REQUEST_FILE.exists():
        REQUEST_FILE.unlink()

    if RESPONSE_FILE.exists():
        RESPONSE_FILE.unlink()

    number = random.randint(1, 1000)

    print(f"Generated number: {number}")

    start = time.perf_counter()

    REQUEST_FILE.write_text(str(number))

    while not RESPONSE_FILE.exists():
        time.sleep(0.001)

    returned = RESPONSE_FILE.read_text().strip()

    end = time.perf_counter()

    print(f"Returned number: {returned}")
    print(f"Round-trip time: {(end - start) * 1000:.3f} ms")


if __name__ == "__main__":
    process = multiprocessing.Process(target=client_task)

    process.start()
    process.join()
