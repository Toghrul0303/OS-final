# fileio.py - write and read timings on this machine's disk

import os
import time

from load_params import load_params, print_header

HERE = os.path.dirname(os.path.abspath(__file__))
TEST = os.path.join(HERE, "fileio_test.bin")


def median3(values):
    ordered = sorted(values)
    return ordered[1]


def mb_per_s(megabytes, seconds):
    if seconds <= 0:
        return 0.0
    return megabytes / seconds


def write_file(path, size_bytes, block, fsync_each, fsync_end):
    block_data = b"x" * block
    written = 0
    start = time.perf_counter()
    with open(path, "wb") as f:
        while written < size_bytes:
            n = block
            if size_bytes - written < block:
                n = size_bytes - written
                f.write(block_data[:n])
            else:
                f.write(block_data)
            written += n
            if fsync_each:
                os.fsync(f.fileno())
        if fsync_end:
            os.fsync(f.fileno())
    return time.perf_counter() - start


def read_file(path, block):
    start = time.perf_counter()
    with open(path, "rb") as f:
        while True:
            data = f.read(block)
            if data == b"":
                break
    return time.perf_counter() - start


def measure_write(size_mb, block, fsync_each, fsync_end):
    size_bytes = size_mb * 1024 * 1024
    times = []
    for i in range(3):
        times.append(write_file(TEST, size_bytes, block, fsync_each, fsync_end))
    seconds = median3(times)
    return mb_per_s(size_mb, seconds)


def main():
    params = load_params()
    print_header(params["id"])

    size_mb = params["smb"]
    blocks = [4 * 1024, 64 * 1024, 1024 * 1024]
    names = ["4KB", "64KB", "1MB"]

    print("case MB/s")
    for block, name in zip(blocks, names):
        speed = measure_write(size_mb, block, False, False)
        print(f"write {name} no_fsync {speed:.2f}")

    for block, name in zip(blocks, names):
        speed = measure_write(size_mb, block, False, True)
        print(f"write {name} fsync_end {speed:.2f}")

    speed = measure_write(2, 4 * 1024, True, False)
    print(f"write 2MB 4KB fsync_each {speed:.2f}")

    # make one S MB file, then read it twice in a row
    write_file(TEST, size_mb * 1024 * 1024, 1024 * 1024, False, True)
    first_times = []
    second_times = []
    for i in range(3):
        first_times.append(read_file(TEST, 1024 * 1024))
        second_times.append(read_file(TEST, 1024 * 1024))
    print(f"read first {mb_per_s(size_mb, median3(first_times)):.2f}")
    print(f"read second {mb_per_s(size_mb, median3(second_times)):.2f}")

    if os.path.exists(TEST):
        os.remove(TEST)
    print("test files deleted")


if __name__ == "__main__":
    main()
