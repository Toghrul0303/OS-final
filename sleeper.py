# sleeper.py - sleep 10 ms, one thousand times

import time

from load_params import load_params, print_header


def main():
    params = load_params()
    print_header(params["id"])

    for i in range(1000):
        time.sleep(0.01)

    print("slept 1000 times for 10 ms")


if __name__ == "__main__":
    main()
