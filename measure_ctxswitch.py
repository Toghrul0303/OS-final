# measure_ctxswitch.py - count context switches for burn.py and sleeper.py
# Method: NtQuerySystemInformation(SystemProcessInformation).
# Each thread record contains a cumulative ContextSwitches field.
# The script sums that field for every thread of the target PID.
# Get-Counter on all threads took about 77 seconds on this PC and returned
# invalid samples, and a WMI query took about 8 seconds. Both are too slow
# for a 10-15 second run. The native query was checked against
# Win32_PerfRawData_PerfProc_Thread on one live PID: both reported 4 threads
# and a sum of 40. After that check, this faster query is used.

import ctypes
import os
import subprocess
import sys
import time
from ctypes import wintypes

from load_params import load_params, print_header

ntdll = ctypes.WinDLL("ntdll")
SystemProcessInformation = 5
STATUS_INFO_LENGTH_MISMATCH = 0xC0000004


def query_processes():
    size = 1 << 20
    while True:
        buf = ctypes.create_string_buffer(size)
        retlen = wintypes.ULONG()
        status = ntdll.NtQuerySystemInformation(
            SystemProcessInformation, buf, size, ctypes.byref(retlen)
        )
        status = status & 0xFFFFFFFF
        if status == STATUS_INFO_LENGTH_MISMATCH:
            size *= 2
            continue
        if status != 0:
            raise OSError(hex(status))
        return buf.raw


def process_switches(pid):
    raw = query_processes()
    offset = 0
    while True:
        next_off = int.from_bytes(raw[offset:offset + 4], "little")
        nthreads = int.from_bytes(raw[offset + 4:offset + 8], "little")
        proc_id = int.from_bytes(raw[offset + 0x50:offset + 0x58], "little")
        if proc_id == pid:
            total = 0
            threads_off = offset + 0x100
            thread_size = 80
            for i in range(nthreads):
                base = threads_off + i * thread_size
                total += int.from_bytes(raw[base + 0x40:base + 0x44], "little")
            return nthreads, total
        if next_off == 0:
            return 0, 0
        offset += next_off


def measure(script):
    folder = os.path.dirname(os.path.abspath(__file__))
    proc = subprocess.Popen(
        [sys.executable, os.path.join(folder, script)],
        cwd=folder,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    time.sleep(0.3)
    start_threads, start_total = process_switches(proc.pid)
    last_threads, last_total = start_threads, start_total
    while proc.poll() is None:
        threads, total = process_switches(proc.pid)
        if threads > 0:
            last_threads, last_total = threads, total
        time.sleep(0.05)
    out, err = proc.communicate()
    return {
        "pid": proc.pid,
        "code": proc.returncode,
        "start_threads": start_threads,
        "start_total": start_total,
        "end_threads": last_threads,
        "end_total": last_total,
        "delta": last_total - start_total,
        "stdout": out,
        "stderr": err,
    }


def write_result(f, label, result):
    f.write(f"LABEL {label}\n")
    f.write(f"PID {result['pid']}\n")
    f.write(
        f"START threads {result['start_threads']} switches {result['start_total']}\n"
    )
    f.write(
        f"END threads {result['end_threads']} switches {result['end_total']}\n"
    )
    f.write(f"DELTA {result['delta']}\n")
    f.write(f"EXIT {result['code']}\n")
    f.write("STDOUT\n")
    f.write(result["stdout"])
    if result["stderr"]:
        f.write("STDERR\n")
        f.write(result["stderr"])
    f.write("\n")


def main():
    params = load_params()
    print_header(params["id"])

    burn = measure("burn.py")
    sleeper = measure("sleeper.py")

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "ctxswitch.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("method: NtQuerySystemInformation thread ContextSwitches, summed by PID\n")
        f.write("check: native query matched WMI on one live PID, 4 threads, sum 40\n\n")
        write_result(f, "burn.py", burn)
        write_result(f, "sleeper.py", sleeper)

    print(f"burn delta {burn['delta']}")
    print(f"sleeper delta {sleeper['delta']}")
    print(f"saved {path}")


if __name__ == "__main__":
    main()
