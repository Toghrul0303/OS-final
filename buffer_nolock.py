# buffer_nolock.py - copy of buffer.py with the Lock removed
# Q10 experiment only. buffer.py itself is not changed.

import threading
import time

from load_params import load_params, print_header


def run_buffer(slots, prod, cons, k):
    buf = []
    empty = threading.Semaphore(slots)
    full = threading.Semaphore(0)
    total = 0
    seen = []
    for i in range(k + 1):
        seen.append(0)

    def producer(pid):
        item = pid
        while item <= k:
            empty.acquire()
            buf.append(item)
            full.release()
            item += prod

    def consumer():
        nonlocal total
        while True:
            full.acquire()
            item = buf.pop(0)
            if item != 0:
                total += item
                seen[item] += 1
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

    deadline = time.time() + 5
    for t in threads[:prod]:
        left = deadline - time.time()
        t.join(timeout=max(left, 0))

    if any(t.is_alive() for t in threads[:prod]):
        alive = sum(1 for t in threads if t.is_alive())
        return None, None, None, None, f"TIMEOUT producers still alive, alive_threads {alive}, buf_len {len(buf)}"

    for i in range(cons):
        empty.acquire()
        buf.append(0)
        full.release()

    for t in threads[prod:]:
        left = deadline - time.time()
        t.join(timeout=max(left, 0))

    if any(t.is_alive() for t in threads):
        alive = sum(1 for t in threads if t.is_alive())
        return total, None, None, None, f"TIMEOUT consumers still alive, alive_threads {alive}, buf_len {len(buf)}"

    elapsed = time.perf_counter() - start
    expected = k * (k + 1) // 2
    once = True
    missing = 0
    duplicate = 0
    for item in range(1, k + 1):
        if seen[item] == 0:
            missing += 1
            once = False
        elif seen[item] > 1:
            duplicate += 1
            once = False
    note = f"missing {missing} duplicate {duplicate}"
    return total, expected, once, elapsed, note


def main():
    params = load_params()
    print_header(params["id"])

    prod = params["prod"]
    cons = params["cons"]
    slots = params["buf"]
    k = params["k"]

    for run in range(1, 6):
        total, expected, once, elapsed, note = run_buffer(slots, prod, cons, k)
        if total is None:
            print(f"run {run} {note}")
        else:
            print(f"run {run} SUM {total} EXPECTED {expected} once {once} time {elapsed:.4f} s {note}")


if __name__ == "__main__":
    main()
