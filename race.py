# race.py - lost updates on a shared counter, then the same work with a Lock

import sys
import threading
import time

from load_params import load_params, print_header

counter = 0
lock = threading.Lock()


def add_many(times, use_lock):
    global counter
    for i in range(times):
        if use_lock:
            lock.acquire()
            counter += 1
            lock.release()
        else:
            counter += 1


def run_once(prod, times, use_lock):
    global counter
    counter = 0
    threads = []
    start = time.perf_counter()
    for i in range(prod):
        t = threading.Thread(target=add_many, args=(times, use_lock))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - start
    return counter, elapsed


def main():
    params = load_params()
    print_header(params["id"])

    prod = params["prod"]
    times = 200000
    expected = prod * times
    print(f"threads {prod} each {times} expected {expected}")

    lost_any = False
    unlocked_time = 0
    for run in range(1, 6):
        total, elapsed = run_once(prod, times, False)
        unlocked_time += elapsed
        lost = expected - total
        if lost > 0:
            lost_any = True
        print(f"unlocked run {run} total {total} lost {lost} time {elapsed:.4f} s")

    if not lost_any:
        # a smaller switch interval makes the interpreter change threads more often
        sys.setswitchinterval(0.000001)
        print("no lost update, retry with sys.setswitchinterval(0.000001)")
        for run in range(1, 6):
            total, elapsed = run_once(prod, times, False)
            lost = expected - total
            print(f"retry run {run} total {total} lost {lost} time {elapsed:.4f} s")

    locked_total, locked_time = run_once(prod, times, True)
    print(f"locked total {locked_total} time {locked_time:.4f} s")
    print(f"unlocked average time {unlocked_time / 5:.4f} s")


if __name__ == "__main__":
    main()
