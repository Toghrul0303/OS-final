# philo.py - dining philosophers: a deadlock on purpose, then a fix

import threading
import time

from load_params import load_params, print_header

N = 5


def run_deadlock():
    forks = []
    held_by = []
    for i in range(N):
        forks.append(threading.Lock())
        held_by.append(None)
    eaten = []
    last_eat = [time.time()]
    stop = [False]
    state_lock = threading.Lock()

    for i in range(N):
        eaten.append(0)

    def philosopher(pid):
        left = pid
        right = (pid + 1) % N
        while not stop[0]:
            forks[left].acquire()
            with state_lock:
                held_by[left] = pid
            time.sleep(0.1)
            forks[right].acquire()
            with state_lock:
                held_by[right] = pid
                eaten[pid] += 1
                last_eat[0] = time.time()
            forks[right].release()
            forks[left].release()
            with state_lock:
                held_by[right] = None
                held_by[left] = None

    def watchdog():
        while not stop[0]:
            time.sleep(0.2)
            with state_lock:
                quiet = time.time() - last_eat[0]
                snapshot = list(held_by)
            if quiet >= 3:
                print("DEADLOCK")
                for i in range(N):
                    print(f"fork {i} held_by {snapshot[i]}")
                stop[0] = True
                return

    threads = []
    for pid in range(N):
        t = threading.Thread(target=philosopher, args=(pid,), daemon=True)
        threads.append(t)
        t.start()
    watch = threading.Thread(target=watchdog)
    watch.start()
    watch.join()
    print("version 1 stopped after deadlock")


def run_fixed():
    forks = []
    for i in range(N):
        forks.append(threading.Lock())
    eaten = []
    for i in range(N):
        eaten.append(0)
    stop = [False]
    lock = threading.Lock()

    def philosopher(pid):
        left = pid
        right = (pid + 1) % N
        # always take the lower numbered fork first, so the wait cycle cannot form
        first = left
        second = right
        if right < left:
            first = right
            second = left
        while not stop[0]:
            forks[first].acquire()
            forks[second].acquire()
            with lock:
                eaten[pid] += 1
            forks[second].release()
            forks[first].release()

    threads = []
    for pid in range(N):
        t = threading.Thread(target=philosopher, args=(pid,))
        threads.append(t)
        t.start()

    time.sleep(30)
    stop[0] = True
    for t in threads:
        t.join()

    print("version 2 ran 30 seconds with no deadlock")
    for pid in range(N):
        print(f"philosopher {pid} ate {eaten[pid]}")


def main():
    params = load_params()
    print_header(params["id"])
    print("wait-for: each philosopher holds left fork and waits for right fork")
    run_deadlock()
    run_fixed()


if __name__ == "__main__":
    main()
