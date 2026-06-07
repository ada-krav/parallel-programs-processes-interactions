import threading
import random
import time


NUM_ACCOUNTS = 100
NUM_THREADS = 1000
INITIAL_BALANCE = 1000
OPERATIONS_PER_THREAD = 100


class Account:
    def __init__(self, account_id, balance):
        self.id = account_id
        self.balance = balance
        self.lock = threading.Lock()


def create_accounts():
    return [Account(i, INITIAL_BALANCE) for i in range(NUM_ACCOUNTS)]

def transfer(accounts: list[Account], avoid_race_condition: bool = False, avoid_dead_lock: bool = False):
    for _ in range(OPERATIONS_PER_THREAD):
        src, dst = random.sample(accounts, 2)
        amount = random.randint(1, 50)

        if not avoid_race_condition:
        # there was a condition to not have negative balance
            if src.balance >= amount:
                src_balance = src.balance
                dst_balance = dst.balance

                # Artificial delay, otherwise thread has no reason to switch
                time.sleep(0.00001)

                src.balance = src_balance - amount
                dst.balance = dst_balance + amount

        else:
            if avoid_dead_lock:
                first, second = (src, dst) if src.id < dst.id else (dst, src)

            else:
                first = src
                second = dst

            with first.lock:
                with second.lock:
                    if src.balance >= amount:
                        src_balance = src.balance
                        dst_balance = dst.balance

                        time.sleep(0.00001)

                        src.balance = src_balance - amount
                        dst.balance = dst_balance + amount

running_plans = {
    "Race condition demonstration": [create_accounts(), False, False],
    "Race condition and deadlock fixed": [create_accounts(), True, True],
    "Race condition fixed but deadlock presenting": [create_accounts(), True, False],
}


for name, data in running_plans.items():
    print(name)
    accounts, avoid_race_condition, avoid_dead_lock = data
    initial_total = sum(a.balance for a in accounts)

    print("Initial total:", initial_total)

    threads = []

    for _ in range(NUM_THREADS):
        t = threading.Thread(
            target=transfer, args=(accounts, avoid_race_condition, avoid_dead_lock)
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    final_total = sum(a.balance for a in accounts)

    print("Final:", final_total)
    print("Difference:", final_total - initial_total)
