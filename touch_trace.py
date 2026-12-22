# touch_trace.py - copy of the touch experiment that records page faults and memory
# at three moments: before pass 1, after pass 1, after pass 2.
# Numbers come from Win32_PerfRawData_PerfProc_Process for this PID.
# PageFaultCount is the raw cumulative count. WorkingSet is the raw byte size.

import mmap
import os
import subprocess
import time

from load_params import load_params, print_header


def read_process_counters(pid):
    # PowerShell/WMI, no extra Python packages
    cmd = [
        "powershell",
        "-NoProfile",
        "-Command",
        (
            "$p = Get-CimInstance Win32_PerfRawData_PerfProc_Process | "
            f"Where-Object {{ $_.IDProcess -eq {pid} }}; "
            "Write-Output ($p.PageFaultsPersec.ToString() + ' ' + $p.WorkingSet.ToString())"
        ),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    faults, working = out.split()
    return int(faults), int(working)


def touch_pass(mem, size, page):
    offset = 0
    while offset < size:
        mem[offset] = 1
        offset += page


def snapshot(label, pid):
    faults, working = read_process_counters(pid)
    print(f"{label} PageFaultCount {faults} WorkingSetSize {working}")
    return faults, working


def main():
    params = load_params()
    print_header(params["id"])

    half_mb = params["smb"] // 2
    size = half_mb * 1024 * 1024
    page = mmap.PAGESIZE
    pid = os.getpid()
    print(f"pid {pid} reserve_mb {half_mb} page_size {page}")

    mem = mmap.mmap(-1, size)

    before = snapshot("before_pass1", pid)
    start = time.perf_counter()
    touch_pass(mem, size, page)
    first = time.perf_counter() - start
    after1 = snapshot("after_pass1", pid)

    start = time.perf_counter()
    touch_pass(mem, size, page)
    second = time.perf_counter() - start
    after2 = snapshot("after_pass2", pid)
    mem.close()

    print(f"first {first:.4f} s second {second:.4f} s")
    print(
        "fault_delta_pass1 "
        f"{after1[0] - before[0]} fault_delta_pass2 {after2[0] - after1[0]}"
    )


if __name__ == "__main__":
    main()
