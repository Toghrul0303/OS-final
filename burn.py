# burn.py - calculate for about 15 seconds and print how long it took

import time

from load_params import load_params, print_header


def burn(seconds):
    # keep the CPU busy until the time limit is reached
    start = time.perf_counter()
    count = 0
    while time.perf_counter() - start < seconds:
        count = count + 1
    elapsed = time.perf_counter() - start
    return elapsed, count


def main():
    params = load_params()
    print_header(params["id"])

    elapsed, count = burn(15)
    print(f"burn took {elapsed:.2f} seconds")
    print(f"loops {count}")


if __name__ == "__main__":
    main()
