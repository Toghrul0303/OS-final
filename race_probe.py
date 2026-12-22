# race_probe.py - EXTRA experiment, not a replacement for race.py
# Same 3 threads x 200000 increments, but the counter is read, then
# time.sleep(0), then written back. This makes a lost update easier to see.

import threading
import time

from load_params import load_params, print_header

counter = 0


def add_many(times):
    global counter
    for i in range(times):
        value = counter
        time.sleep(0)
        counter = value + 1


def run_once(prod, times):
    global counter
    counter = 0
    threads = []
    start = time.perf_counter()
    for i in range(prod):
        t = threading.Thread(target=add_many, args=(times,))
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
    print(f"EXTRA probe threads {prod} each {times} expected {expected}")

    for run in range(1, 6):
        total, elapsed = run_once(prod, times)
        lost = expected - total
        print(f"probe run {run} total {total} lost {lost} time {elapsed:.4f} s")


if __name__ == "__main__":
    main()
