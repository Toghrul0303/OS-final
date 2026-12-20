# sched.py - FCFS, SJF, Round Robin, and SRTF for the jobs in params.txt

from load_params import load_params, print_header


def copy_jobs(jobs):
    # each algorithm gets its own remaining time and result fields
    copies = []
    for job in jobs:
        copies.append({
            "name": job["name"],
            "num": job["num"],
            "arrival": job["arrival"],
            "burst": job["burst"],
            "priority": job["priority"],
            "remaining": job["burst"],
            "first": None,
            "completion": None,
        })
    return copies


def add_slice(gantt, name, start, end):
    # join this run with the previous one if the same job kept the CPU
    if gantt and gantt[-1][0] == name and gantt[-1][2] == start:
        gantt[-1] = (name, gantt[-1][1], end)
    else:
        gantt.append((name, start, end))


def gantt_line(gantt):
    parts = []
    for name, start, end in gantt:
        parts.append(f"|{name} {start}-{end} ")
    return "".join(parts)


def averages(jobs):
    n = len(jobs)
    wait_sum = 0
    tat_sum = 0
    resp_sum = 0
    for job in jobs:
        tat = job["completion"] - job["arrival"]
        wait = tat - job["burst"]
        resp = job["first"] - job["arrival"]
        wait_sum += wait
        tat_sum += tat
        resp_sum += resp
    return wait_sum / n, tat_sum / n, resp_sum / n


def print_result(alg, gantt, jobs):
    print(gantt_line(gantt))
    w, tat, r = averages(jobs)
    print(f"AVG {alg} W={w:.2f} TAT={tat:.2f} R={r:.2f}")


def ready_jobs(jobs, time):
    ready = []
    for job in jobs:
        if job["arrival"] <= time and job["remaining"] > 0:
            ready.append(job)
    return ready


def next_arrival(jobs, time):
    later = []
    for job in jobs:
        if job["arrival"] > time and job["remaining"] > 0:
            later.append(job["arrival"])
    return min(later)


def pick_fcfs(ready):
    # earlier arrival, then smaller job number
    best = ready[0]
    for job in ready[1:]:
        if (job["arrival"], job["num"]) < (best["arrival"], best["num"]):
            best = job
    return best


def pick_sjf(ready):
    # shorter burst first; ties use the same arrival / job-number rule
    best = ready[0]
    for job in ready[1:]:
        key_job = (job["burst"], job["arrival"], job["num"])
        key_best = (best["burst"], best["arrival"], best["num"])
        if key_job < key_best:
            best = job
    return best


def fcfs(jobs):
    jobs = copy_jobs(jobs)
    time = 0
    done = 0
    gantt = []
    while done < len(jobs):
        ready = ready_jobs(jobs, time)
        if not ready:
            start = time
            time = next_arrival(jobs, time)
            add_slice(gantt, "IDLE", start, time)
            continue
        job = pick_fcfs(ready)
        job["first"] = time
        start = time
        time = time + job["burst"]
        job["remaining"] = 0
        job["completion"] = time
        add_slice(gantt, job["name"], start, time)
        done += 1
    return gantt, jobs


def sjf(jobs):
    jobs = copy_jobs(jobs)
    time = 0
    done = 0
    gantt = []
    while done < len(jobs):
        ready = ready_jobs(jobs, time)
        if not ready:
            start = time
            time = next_arrival(jobs, time)
            add_slice(gantt, "IDLE", start, time)
            continue
        job = pick_sjf(ready)
        job["first"] = time
        start = time
        time = time + job["burst"]
        job["remaining"] = 0
        job["completion"] = time
        add_slice(gantt, job["name"], start, time)
        done += 1
    return gantt, jobs


def enqueue_arrived(jobs, queue, seen, time):
    # jobs that arrived at or before time, earlier arrival then smaller number
    newly = []
    for job in jobs:
        if job["name"] not in seen and job["arrival"] <= time:
            newly.append(job)
    newly.sort(key=lambda job: (job["arrival"], job["num"]))
    for job in newly:
        queue.append(job)
        seen.add(job["name"])


def rr(jobs, quantum):
    jobs = copy_jobs(jobs)
    queue = []
    seen = set()
    time = 0
    done = 0
    gantt = []
    enqueue_arrived(jobs, queue, seen, time)

    while done < len(jobs):
        if not queue:
            start = time
            time = next_arrival(jobs, time)
            add_slice(gantt, "IDLE", start, time)
            enqueue_arrived(jobs, queue, seen, time)
            continue

        job = queue.pop(0)
        if job["first"] is None:
            job["first"] = time

        run = quantum
        if job["remaining"] < quantum:
            run = job["remaining"]

        start = time
        time = time + run
        job["remaining"] -= run
        add_slice(gantt, job["name"], start, time)

        # new arrivals join before the job that just used its quantum
        enqueue_arrived(jobs, queue, seen, time)

        if job["remaining"] > 0:
            queue.append(job)
        else:
            job["completion"] = time
            done += 1

    return gantt, jobs


def pick_srtf(ready):
    best = ready[0]
    for job in ready[1:]:
        key_job = (job["remaining"], job["arrival"], job["num"])
        key_best = (best["remaining"], best["arrival"], best["num"])
        if key_job < key_best:
            best = job
    return best


def srtf(jobs):
    jobs = copy_jobs(jobs)
    time = 0
    done = 0
    gantt = []
    current = None

    while done < len(jobs):
        ready = ready_jobs(jobs, time)
        if not ready:
            start = time
            time = time + 1
            add_slice(gantt, "IDLE", start, time)
            current = None
            continue

        best = pick_srtf(ready)
        # if the running job is equally short, it keeps the CPU
        if current is not None and current["remaining"] > 0:
            if current["remaining"] <= best["remaining"]:
                best = current

        if best["first"] is None:
            best["first"] = time

        start = time
        best["remaining"] -= 1
        time = time + 1
        add_slice(gantt, best["name"], start, time)

        if best["remaining"] == 0:
            best["completion"] = time
            done += 1
            current = None
        else:
            current = best

    return gantt, jobs


def main():
    params = load_params()
    print_header(params["id"])

    jobs = params["jobs"]
    quantum = params["q"]

    gantt, result = fcfs(jobs)
    print_result("FCFS", gantt, result)

    gantt, result = sjf(jobs)
    print_result("SJF", gantt, result)

    gantt, result = rr(jobs, quantum)
    print_result("RR", gantt, result)

    # this student ID has variant V=1, which is SRTF
    if params["v"] == 1:
        gantt, result = srtf(jobs)
        print_result("SRTF", gantt, result)


if __name__ == "__main__":
    main()
