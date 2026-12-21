# paging.py - FIFO, LRU, OPT, and Clock for the reference string in params.txt

import random
import sys

from load_params import load_params, print_header


def empty_frames(n):
    # every frame starts empty
    frames = []
    for i in range(n):
        frames.append(None)
    return frames


def frame_text(frames):
    parts = []
    for page in frames:
        if page is None:
            parts.append("-")
        else:
            parts.append(str(page))
    return " ".join(parts)


def find_page(frames, page):
    for i in range(len(frames)):
        if frames[i] == page:
            return i
    return -1


def first_empty(frames):
    for i in range(len(frames)):
        if frames[i] is None:
            return i
    return -1


def fifo(ref, n, show_steps):
    frames = empty_frames(n)
    loaded_at = []
    for i in range(n):
        loaded_at.append(-1)
    faults = 0
    time = 0

    for page in ref:
        time += 1
        hit = find_page(frames, page) != -1
        if not hit:
            faults += 1
            slot = first_empty(frames)
            if slot == -1:
                # replace the page that was loaded earliest
                slot = 0
                for i in range(1, n):
                    if loaded_at[i] < loaded_at[slot]:
                        slot = i
            frames[slot] = page
            loaded_at[slot] = time
        if show_steps:
            kind = "hit" if hit else "fault"
            print(f"FIFO F={n} step {time} page {page} [{frame_text(frames)}] {kind}")

    return faults


def lru(ref, n, show_steps):
    frames = empty_frames(n)
    last_used = []
    for i in range(n):
        last_used.append(-1)
    faults = 0
    time = 0

    for page in ref:
        time += 1
        slot = find_page(frames, page)
        hit = slot != -1
        if hit:
            last_used[slot] = time
        else:
            faults += 1
            slot = first_empty(frames)
            if slot == -1:
                # replace the page whose last use is oldest
                slot = 0
                for i in range(1, n):
                    if last_used[i] < last_used[slot]:
                        slot = i
            frames[slot] = page
            last_used[slot] = time
        if show_steps:
            kind = "hit" if hit else "fault"
            print(f"LRU F={n} step {time} page {page} [{frame_text(frames)}] {kind}")

    return faults


def next_use(ref, start, page):
    # look forward from the step after the current one
    for i in range(start, len(ref)):
        if ref[i] == page:
            return i
    return len(ref) + 1


def opt(ref, n, show_steps):
    frames = empty_frames(n)
    loaded_at = []
    for i in range(n):
        loaded_at.append(-1)
    faults = 0
    time = 0

    for step in range(len(ref)):
        page = ref[step]
        time += 1
        hit = find_page(frames, page) != -1
        if not hit:
            faults += 1
            slot = first_empty(frames)
            if slot == -1:
                # farthest next use; a tie keeps the page loaded earliest
                slot = 0
                best_next = next_use(ref, step + 1, frames[0])
                for i in range(1, n):
                    nxt = next_use(ref, step + 1, frames[i])
                    if nxt > best_next:
                        best_next = nxt
                        slot = i
                    elif nxt == best_next and loaded_at[i] < loaded_at[slot]:
                        slot = i
            frames[slot] = page
            loaded_at[slot] = time
        if show_steps:
            kind = "hit" if hit else "fault"
            print(f"OPT F={n} step {time} page {page} [{frame_text(frames)}] {kind}")

    return faults


def clock(ref, n, show_steps):
    frames = empty_frames(n)
    refbit = []
    for i in range(n):
        refbit.append(0)
    hand = 0
    faults = 0
    time = 0

    for page in ref:
        time += 1
        slot = find_page(frames, page)
        hit = slot != -1
        if hit:
            # a hit only sets R = 1; the hand stays where it is
            refbit[slot] = 1
        else:
            faults += 1
            if first_empty(frames) != -1:
                # frames fill in order because the hand starts at 0
                frames[hand] = page
                refbit[hand] = 1
                hand = (hand + 1) % n
            else:
                while refbit[hand] == 1:
                    refbit[hand] = 0
                    hand = (hand + 1) % n
                frames[hand] = page
                refbit[hand] = 1
                hand = (hand + 1) % n
        if show_steps:
            kind = "hit" if hit else "fault"
            bits = " ".join(str(b) for b in refbit)
            print(
                f"CLOCK F={n} step {time} page {page} "
                f"[{frame_text(frames)}] R=[{bits}] hand={hand} {kind}"
            )

    return faults


def fifo_faults(ref, n):
    # same FIFO rule, used by the Belady search
    return fifo(ref, n, False)


def same_shape(ref, example):
    # true if ref is only a renaming of the example pages
    mapping = {}
    used = set()
    for page, sample in zip(ref, example):
        if page in mapping:
            if mapping[page] != sample:
                return False
        else:
            if sample in used:
                return False
            mapping[page] = sample
            used.add(sample)
    return True


def find_belady():
    # search length-12 strings; do not paste a textbook example
    rng = random.Random(21)
    classic = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    for attempt in range(2000000):
        candidate = []
        for i in range(12):
            candidate.append(rng.randrange(7))
        if candidate == classic or same_shape(candidate, classic):
            continue
        faults3 = fifo_faults(candidate, 3)
        faults4 = fifo_faults(candidate, 4)
        if faults4 > faults3:
            return candidate, faults3, faults4
    return None, 0, 0


def print_faults(alg, n, count):
    print(f"FAULTS {alg} F={n} {count}")


def main():
    params = load_params()
    print_header(params["id"])

    ref = params["ref"]
    frames = params["frames"]
    show_steps = "--steps" in sys.argv

    algorithms = [
        ("FIFO", fifo),
        ("LRU", lru),
        ("OPT", opt),
        ("CLOCK", clock),
    ]

    for n in (frames, frames + 1):
        for name, func in algorithms:
            count = func(ref, n, show_steps)
            print_faults(name, n, count)

    found, faults3, faults4 = find_belady()
    if found is None:
        print("BELADY none found")
    else:
        text = " ".join(str(p) for p in found)
        print(f"BELADY {text}")
        print(f"BELADY FIFO F=3 {faults3} F=4 {faults4}")


if __name__ == "__main__":
    main()
