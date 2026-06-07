import multiprocessing
import random
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PIPE_OUT = BASE_DIR / "shared" / "py_to_java"
PIPE_IN = BASE_DIR / "shared" / "java_to_py"


def client_task():

    number = random.randint(1, 1000)

    print(f"Generated number: {number}")

    start = time.perf_counter()

    with open(PIPE_OUT, "w") as pipe:
        pipe.write(f"{number}\n")

    with open(PIPE_IN, "r") as pipe:
        returned = pipe.readline().strip()

    end = time.perf_counter()

    print(f"Returned number: {returned}")
    print(f"Round-trip time: {(end - start) * 1000:.3f} ms")


if __name__ == "__main__":
    process = multiprocessing.Process(target=client_task)

    process.start()
    process.join()
