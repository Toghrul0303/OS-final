# load_params.py - read every personal number from params.txt
# Later programs import load_params() so the numbers are never typed in code.

import os
import socket
from datetime import datetime


def params_path():
    # params.txt sits next to this file, even if the command is run elsewhere
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "params.txt")


def load_params(path=None):
    if path is None:
        path = params_path()

    # utf-8-sig drops a BOM if Windows saved one at the start of the file
    with open(path, encoding="utf-8-sig") as f:
        lines = [line.rstrip("\n") for line in f]

    data = {}
    jobs = []
    reading_jobs = False

    for line in lines:
        text = line.strip()
        if text == "":
            continue

        # job lines look like: P1 0 10 5
        if reading_jobs and text.startswith("P"):
            name, arrival, burst, priority = text.split()
            jobs.append({
                "name": name,
                "num": int(name[1:]),
                "arrival": int(arrival),
                "burst": int(burst),
                "priority": int(priority),
            })
            continue

        if text.startswith("Jobs"):
            reading_jobs = True
            continue

        if text.startswith("Frames"):
            reading_jobs = False

        if ":" not in text:
            continue

        label, value = text.split(":", 1)
        label = label.strip()
        value = value.strip()

        if label == "Student ID":
            data["id"] = value
        elif label == "Variant V":
            # "1 -> SRTF" : keep the number and the name
            left, right = value.split("->")
            data["v"] = int(left.strip())
            data["variant"] = right.strip()
        elif label == "RR quantum Q":
            data["q"] = int(value)
        elif label == "Frames F":
            data["frames"] = int(value)
        elif label == "Reference str":
            data["ref"] = [int(x) for x in value.split()]
        elif label == "Buffer slots":
            # "5  producers: 3  consumers: 3  items K: 3300"
            parts = value.replace("producers:", " ").replace("consumers:", " ")
            parts = parts.replace("items K:", " ").split()
            data["buf"] = int(parts[0])
            data["prod"] = int(parts[1])
            data["cons"] = int(parts[2])
            data["k"] = int(parts[3])
        elif label == "File size":
            data["smb"] = int(value.split()[0])
        elif label == "Disk head":
            data["head"] = int(value.split()[0])
        elif label == "Disk requests":
            data["disk"] = [int(x) for x in value.split()]

    data["jobs"] = jobs
    return data


def print_header(student_id):
    # required first line of every program
    host = socket.gethostname()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"ID={student_id} HOST={host} TIME={now}")
