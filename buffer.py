# buffer.py - bounded buffer with two semaphores and one Lock

import threading
import time

from load_params import load_params, print_header


def run_buffer(slots, prod, cons, k):
    buf = []
    empty = threading.Semaphore(slots)
    full = threading.Semaphore(0)
    lock = threading.Lock()
    total = 0
    seen = []
    for i in range(k + 1):
        seen.append(0)

    def producer(pid):
        item = pid
        while item <= k:
            empty.acquire()
            lock.acquire()
            buf.append(item)
            lock.release()
            full.release()
            item += prod

    def consumer():
        nonlocal total
        while True:
            full.acquire()
            lock.acquire()
            item = buf.pop(0)
            if item != 0:
                total += item
                seen[item] += 1
            lock.release()
            empty.release()
            if item == 0:
                break

    threads = []
    start = time.perf_counter()
    for pid in range(1, prod + 1):
        t = threading.Thread(target=producer, args=(pid,))
        threads.append(t)
        t.start()
    for i in range(cons):
        t = threading.Thread(target=consumer)
        threads.append(t)
        t.start()

    for t in threads[:prod]:
        t.join()

    # one stop token per consumer, after every real item is in
    for i in range(cons):
        empty.acquire()
        lock.acquire()
        buf.append(0)
        lock.release()
        full.release()

    for t in threads[prod:]:
        t.join()
    elapsed = time.perf_counter() - start

    expected = k * (k + 1) // 2
    once = True
    for item in range(1, k + 1):
        if seen[item] != 1:
            once = False
    return total, expected, once, elapsed


def main():
    params = load_params()
    print_header(params["id"])

    prod = params["prod"]
    cons = params["cons"]
    buf_slots = params["buf"]
    k = params["k"]

    sizes = [1, buf_slots, 10 * buf_slots]
    for slots in sizes:
        total, expected, once, elapsed = run_buffer(slots, prod, cons, k)
        print(f"slots {slots} time {elapsed:.4f} s once {once}")
        if slots == buf_slots:
            print(f"SUM {total} EXPECTED {expected}")


if __name__ == "__main__":
    main()
