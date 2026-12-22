# disk.py - FCFS, SSTF, SCAN, and C-LOOK for the requests in params.txt

from load_params import load_params, print_header


def move(head, target):
    dist = head - target
    if dist < 0:
        dist = -dist
    return dist


def print_order(alg, order, total):
    text = " ".join(str(x) for x in order)
    print(f"{alg} order {text}")
    print(f"TOTAL {alg} {total}")


def fcfs(head, requests):
    order = []
    total = 0
    pos = head
    for req in requests:
        order.append(req)
        total += move(pos, req)
        pos = req
    return order, total


def sstf(head, requests):
    left = list(requests)
    order = []
    total = 0
    pos = head
    while left:
        best = left[0]
        best_dist = move(pos, best)
        for req in left[1:]:
            dist = move(pos, req)
            # closer wins; a tie goes to the lower cylinder
            if dist < best_dist or (dist == best_dist and req < best):
                best = req
                best_dist = dist
        order.append(best)
        total += best_dist
        pos = best
        left.remove(best)
    return order, total


def scan(head, requests):
    # move toward 199 first, go all the way to 199, then serve downward
    up = []
    down = []
    for req in requests:
        if req >= head:
            up.append(req)
        else:
            down.append(req)
    up.sort()
    down.sort(reverse=True)

    order = []
    total = 0
    pos = head
    for req in up:
        order.append(req)
        total += move(pos, req)
        pos = req
    if pos != 199:
        total += move(pos, 199)
        pos = 199
    for req in down:
        order.append(req)
        total += move(pos, req)
        pos = req
    return order, total


def clook(head, requests):
    # serve upward to the highest request, jump to the lowest, continue up
    up = []
    low = []
    for req in requests:
        if req >= head:
            up.append(req)
        else:
            low.append(req)
    up.sort()
    low.sort()

    order = []
    total = 0
    pos = head
    for req in up:
        order.append(req)
        total += move(pos, req)
        pos = req
    if low:
        # the jump back to the lowest waiting request counts as movement
        total += move(pos, low[0])
        pos = low[0]
        order.append(low[0])
        for req in low[1:]:
            order.append(req)
            total += move(pos, req)
            pos = req
    return order, total


def main():
    params = load_params()
    print_header(params["id"])

    head = params["head"]
    requests = params["disk"]
    print(f"head {head}")

    order, total = fcfs(head, requests)
    print_order("FCFS", order, total)

    order, total = sstf(head, requests)
    print_order("SSTF", order, total)

    order, total = scan(head, requests)
    print_order("SCAN", order, total)

    order, total = clook(head, requests)
    print_order("CLOOK", order, total)


if __name__ == "__main__":
    main()
