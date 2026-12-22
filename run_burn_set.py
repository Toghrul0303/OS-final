# run_burn_set.py - launch burn.py copies and save the B3 timing table
# N is the number of logical processors on this machine, from os.cpu_count().

import os
import subprocess
import sys
import ctypes

from load_params import load_params, print_header

IDLE_PRIORITY_CLASS = 0x00000040
PROCESS_SET_INFORMATION = 0x0200
PROCESS_QUERY_INFORMATION = 0x0400


def set_idle_priority(pid):
    # Windows Idle priority class, the lowest normal priority class
    kernel32 = ctypes.windll.kernel32
    handle = kernel32.OpenProcess(
        PROCESS_SET_INFORMATION | PROCESS_QUERY_INFORMATION, False, pid
    )
    if not handle:
        raise OSError(f"OpenProcess failed for pid {pid}")
    ok = kernel32.SetPriorityClass(handle, IDLE_PRIORITY_CLASS)
    kernel32.CloseHandle(handle)
    if not ok:
        raise OSError(f"SetPriorityClass failed for pid {pid}")


def parse_burn_time(text):
    for line in text.splitlines():
        if line.startswith("burn took "):
            # "burn took 15.00 seconds"
            return float(line.split()[2])
    raise ValueError("burn.py output had no 'burn took' line")


def run_group(label, count, idle_half):
    folder = os.path.dirname(os.path.abspath(__file__))
    burn = os.path.join(folder, "burn.py")
    procs = []
    idle_flags = []

    for i in range(count):
        use_idle = idle_half and i >= count // 2
        proc = subprocess.Popen(
            [sys.executable, burn],
            cwd=folder,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if use_idle:
            set_idle_priority(proc.pid)
        procs.append(proc)
        idle_flags.append(use_idle)

    rows = []
    for i, proc in enumerate(procs):
        out, err = proc.communicate()
        if proc.returncode != 0:
            raise RuntimeError(f"burn.py failed: {err}")
        seconds = parse_burn_time(out)
        kind = "idle" if idle_flags[i] else "normal"
        rows.append((i + 1, proc.pid, kind, seconds))

    return label, rows


def summarize(rows, kind=None):
    times = []
    for row in rows:
        if kind is None or row[2] == kind:
            times.append(row[3])
    return min(times), sum(times) / len(times), max(times), len(times)


def write_group(f, label, rows):
    f.write(f"GROUP {label}\n")
    for num, pid, kind, seconds in rows:
        f.write(f"copy {num} pid {pid} priority {kind} time {seconds:.2f}\n")
    low, avg, high, n = summarize(rows)
    f.write(f"SUMMARY {label} n={n} min={low:.2f} avg={avg:.2f} max={high:.2f}\n")
    kinds = set(row[2] for row in rows)
    if "idle" in kinds and "normal" in kinds:
        low, avg, high, n = summarize(rows, "normal")
        f.write(f"SUMMARY {label} normal n={n} min={low:.2f} avg={avg:.2f} max={high:.2f}\n")
        low, avg, high, n = summarize(rows, "idle")
        f.write(f"SUMMARY {label} idle n={n} min={low:.2f} avg={avg:.2f} max={high:.2f}\n")
    f.write("\n")


def main():
    params = load_params()
    print_header(params["id"])

    n = os.cpu_count()
    print(f"logical_processors {n}")

    groups = [
        run_group(f"N={n}", n, False),
        run_group(f"2N={2 * n}", 2 * n, False),
        run_group(f"2N={2 * n} half idle", 2 * n, True),
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "burn_table.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        print_header_to_file(f, params["id"])
        f.write(f"logical_processors {n}\n\n")
        for label, rows in groups:
            write_group(f, label, rows)
            print(f"finished {label}")

    print(f"saved {out_path}")


def print_header_to_file(f, student_id):
    import socket
    from datetime import datetime
    host = socket.gethostname()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    f.write(f"ID={student_id} HOST={host} TIME={now}\n")


if __name__ == "__main__":
    main()
