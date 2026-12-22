# buffer_lockfirst.py - copy of buffer.py that takes the Lock before the semaphore
# Q10 experiment only. buffer.py itself is not changed.

import threading
import time

from load_params import load_params, print_header


def main():
    params = load_params()
    print_header(params["id"])

    slots = params["buf"]
    prod_n = params["prod"]
    cons_n = params["cons"]
    k = params["k"]

    buf = []
    empty = threading.Semaphore(slots)
    full = threading.Semaphore(0)
    lock = threading.Lock()
    state = {"produced": 0, "consumed": 0}

    def producer(pid):
        item = pid
        while item <= k:
            # lock first, then wait for a free slot
            lock.acquire()
            empty.acquire()
            buf.append(item)
            state["produced"] += 1
            empty_release_later = True
            lock.release()
            if empty_release_later:
                full.release()
            item += prod_n

    def consumer():
        while True:
            lock.acquire()
            full.acquire()
            item = buf.pop(0)
            if item != 0:
                state["consumed"] += 1
            lock.release()
            empty.release()
            if item == 0:
                break

    threads = []
    for pid in range(1, prod_n + 1):
        t = threading.Thread(target=producer, args=(pid,), daemon=True)
        threads.append(t)
        t.start()
    for i in range(cons_n):
        t = threading.Thread(target=consumer, daemon=True)
        threads.append(t)
        t.start()

    time.sleep(3)
    alive = sum(1 for t in threads if t.is_alive())
    print(f"after 3 s alive_threads {alive} produced {state['produced']} consumed {state['consumed']} buf_len {len(buf)}")
    if alive:
        print("TIMEOUT lock taken before semaphore wait; threads still alive")
    else:
        print("finished without hang")


if __name__ == "__main__":
    main()
