# touch.py - first touch of anonymous memory, then the same pass again

import mmap
import time

from load_params import load_params, print_header


def touch_pass(mem, size, page):
    # write one byte at the start of every page
    offset = 0
    while offset < size:
        mem[offset] = 1
        offset += page


def one_run(size, page):
    # anonymous mmap, not a file
    mem = mmap.mmap(-1, size)
    start = time.perf_counter()
    touch_pass(mem, size, page)
    first = time.perf_counter() - start

    start = time.perf_counter()
    touch_pass(mem, size, page)
    second = time.perf_counter() - start
    mem.close()
    return first, second


def main():
    params = load_params()
    print_header(params["id"])

    # S/2 MB, from the file size in params.txt
    half_mb = params["smb"] // 2
    size = half_mb * 1024 * 1024
    page = mmap.PAGESIZE
    print(f"reserve_mb {half_mb} page_size {page}")

    for run in range(1, 4):
        first, second = one_run(size, page)
        print(f"run {run} first {first:.4f} s second {second:.4f} s")


if __name__ == "__main__":
    main()
