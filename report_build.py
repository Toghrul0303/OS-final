# report_build.py - build report.pdf from saved outputs, machine.md, and photos
# Existing measured numbers are copied from the saved output files.
# New numbers come only from outputs/ files written by real runs.

import os
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "report.pdf")
PHOTOS = os.path.join(ROOT, "photos")


def new_page():
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.patch.set_facecolor("white")
    return fig


def draw_lines(fig, lines, start=0.965, size=8.0, leading=0.0156):
    y = start
    for line, kind in lines:
        if kind == "h":
            fig.text(0.06, y, line, fontsize=12, fontweight="bold", va="top")
            y -= 0.022
        elif kind == "s":
            fig.text(0.06, y, line, fontsize=9.5, fontweight="bold", va="top")
            y -= 0.018
        else:
            fig.text(0.06, y, line, fontsize=size, va="top")
            y -= leading
    return y


def show_image(fig, name, box):
    img = mpimg.imread(os.path.join(PHOTOS, name))
    ax = fig.add_axes(box)
    ax.imshow(img)
    ax.axis("off")


def add_table(fig, box, headers, rows, fontsize=7.0):
    ax = fig.add_axes(box)
    ax.axis("off")
    table = ax.table(
        cellText=rows,
        colLabels=headers,
        loc="upper center",
        cellLoc="left",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(fontsize)
    table.scale(1.0, 1.25)
    for (row, col), cell in table.get_celld().items():
        cell.set_edgecolor("#444444")
        if row == 0:
            cell.set_facecolor("#eeeeee")
            cell.get_text().set_fontweight("bold")
    return table


def draw_wait_for(fig, box):
    ax = fig.add_axes(box)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    xs = [1.0, 2.8, 4.6, 6.4, 8.2]
    labels = ["P0", "P1", "P2", "P3", "P4"]
    for x, label in zip(xs, labels):
        circ = plt.Circle((x, 2.4), 0.42, fill=False, linewidth=1.2)
        ax.add_patch(circ)
        ax.text(x, 2.4, label, ha="center", va="center", fontsize=8)
    for i in range(4):
        ax.annotate(
            "",
            xy=(xs[i + 1] - 0.45, 2.4),
            xytext=(xs[i] + 0.45, 2.4),
            arrowprops=dict(arrowstyle="->", lw=1.1),
        )
    # Return arrow goes under the nodes so P4 points back to P0.
    ax.annotate(
        "",
        xy=(xs[0], 1.95),
        xytext=(xs[4], 1.95),
        arrowprops=dict(arrowstyle="->", lw=1.1, connectionstyle="arc3,rad=-0.45"),
    )
    ax.set_ylim(-0.3, 4)
    ax.text(4.6, -0.05, "P0 -> P1 -> P2 -> P3 -> P4 -> P0", ha="center", fontsize=8)


def main():
    with PdfPages(OUT) as pdf:
        fig = new_page()
        draw_lines(fig, [
            ("OS Final Project report", "h"),
            ("Student ID 240108039    Host LAPTOP-5QPRV49E    Windows 11", "p"),
            ("Python 3.13.3. Numbers below come from params.txt, outputs/, and the paper photos.", "p"),
            ("Part A. Machine profile", "s"),
            ("CPU: Intel Core i9-14900HX, base 2.20 GHz, 1 socket, L1 2.1 MB, L2 32 MB, L3 36 MB.", "p"),
            ("Virtualization enabled. RAM DDR5 5600 MT/s, 2 of 2 SODIMM slots, 292 MB hardware reserved.", "p"),
            ("Disk 0 (C:): SKHynix HFS001TEJ9X115N, 954 GB SSD NVMe, system disk yes, page file yes.", "p"),
            ("Source: Task Manager screenshots photos/a_cpu.png, a_mem.png, a_disk.png.", "p"),
            ("HOST line of every program: LAPTOP-5QPRV49E, same as this machine name.", "p"),
            ("OS version from machine.md: Microsoft Windows 11 Home 10.0.26300.", "p"),
            ("File system NTFS. Cluster size 4096 bytes. Raw measurement: outputs/machine_extra.txt.", "p"),
            ("No terminal screenshot with username and computer name is in photos/.", "p"),
            ("Q1. The process-count guess was furthest from the truth. I predicted 150-200 and the", "p"),
            ("CPU screenshot showed 303 processes. I underestimated background Windows processes.", "p"),
            ("Q2. The machine has 32 logical processors, so up to 32 CPU-bound jobs can run at the", "p"),
            ("same time. A single CPU scheduler still matters because each processor still has to", "p"),
            ("choose which ready thread runs next, and Part B has only 6 jobs.", "p"),
            ("CPU: predicted 24 cores and 32 logical processors. Result: same. Guess was right.", "p"),
            ("RAM: predicted 32 GB. Result: 32.0 GB DDR5, 31.7 GB usable. Guess was right.", "p"),
            ("Processes: predicted 150-200. Result on the CPU screenshot: 303 processes, 5025 threads.", "p"),
            ("Why different: I guessed a quiet desktop and did not count background services.", "p"),
            ("Page size: predicted 4 KB. Result used by touch.py: mmap.PAGESIZE = 4096.", "p"),
        ], start=0.97)
        add_table(
            fig,
            [0.06, 0.36, 0.88, 0.16],
            ["Prediction", "Result", "Why different"],
            [
                ["24 cores, 32 logical", "24 cores, 32 logical processors", "Guess was right"],
                ["RAM 32 GB", "32.0 GB DDR5, 31.7 GB usable", "Guess was right"],
                ["150-200 processes", "303 processes, 5025 threads", "Background processes not counted"],
                ["Page size 4 KB", "mmap.PAGESIZE = 4096", "Guess was right"],
            ],
            fontsize=6.5,
        )
        show_image(fig, "a_cpu.png", [0.04, 0.02, 0.30, 0.32])
        show_image(fig, "a_mem.png", [0.35, 0.02, 0.30, 0.32])
        show_image(fig, "a_disk.png", [0.66, 0.02, 0.30, 0.32])
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        y = draw_lines(fig, [
            ("Part B. CPU scheduling", "h"),
            ("Jobs from params.txt: P1(0,10) P2(6,4) P3(1,11) P4(7,9) P5(6,5) P6(6,7). Q=3. Variant SRTF.", "p"),
            ("Program output, outputs/sched.txt:", "p"),
            ("AVG FCFS W=16.17 TAT=23.83 R=16.17", "p"),
            ("AVG SJF  W=13.00 TAT=20.67 R=13.00", "p"),
            ("AVG RR   W=26.00 TAT=33.67 R=5.67", "p"),
            ("AVG SRTF W=13.00 TAT=20.67 R=13.00", "p"),
            ("Paper vs code: photos/b1.2.jpeg is Round Robin. Paper averages W=26, TAT=33.67, R=5.67.", "p"),
            ("The Gantt order on the paper matches the RR line in sched.txt. Paper and program agree.", "p"),
            ("photos/b1.1.jpeg is SRTF. Paper averages W=13, TAT=20.67, R=13. Program matches.", "p"),
            ("Neither the paper nor the program was wrong.", "p"),
            ("Q3. SJF and SRTF had the lowest average waiting time, 13.00. RR had the lowest", "p"),
            ("average response time, 5.67. They are not the same algorithm because waiting counts", "p"),
            ("all time before completion, while response counts only the time until the first run.", "p"),
            ("RR starts jobs sooner, but a job can wait again after its quantum, so RR waiting is worse.", "p"),
            ("Lowest waiting: predicted SRTF. Result: SJF and SRTF both W=13.00. SRTF tied SJF.", "p"),
            ("Why: on this job set SRTF never preempted, so it ran the same order as SJF.", "p"),
            ("Lowest response: predicted RR. Result: RR R=5.67, the other three had R equal to W.", "p"),
            ("RR was right for response. FCFS W=16.17, RR W=26.00.", "p"),
            ("B3. burn.py alone took 15.00 seconds (outputs/burn.txt). Multi-copy times are in", "p"),
            ("outputs/burn_table.txt. N = 32 logical processors.", "p"),
        ], start=0.97)
        add_table(
            fig,
            [0.06, 0.42, 0.88, 0.14],
            ["Prediction", "Result", "Why different"],
            [
                ["Lowest waiting: SRTF", "SJF and SRTF both W=13.00", "SRTF never preempted on this set"],
                ["Lowest response: RR", "RR R=5.67; others R equal to W", "RR starts jobs sooner"],
            ],
            fontsize=6.5,
        )
        add_table(
            fig,
            [0.06, 0.22, 0.88, 0.18],
            ["Group", "min", "avg", "max"],
            [
                ["N=32 normal", "15.00", "15.00", "15.00"],
                ["2N=64 normal", "15.00", "15.01", "15.08"],
                ["2N=64 half idle, all", "15.00", "15.00", "15.00"],
                ["2N=64 normal copies", "15.00", "15.00", "15.00"],
                ["2N=64 idle copies", "15.00", "15.00", "15.00"],
            ],
            fontsize=6.5,
        )
        draw_lines(fig, [
            ("Q4. In the printed times, the low-priority copies did not finish later: normal avg", "p"),
            ("15.00 and idle avg 15.00, a difference of 0.00 s. Twice as many copies did not take", "p"),
            ("twice as long: N avg 15.00 and 2N avg 15.01. burn.py stops after 15 seconds of", "p"),
            ("wall-clock time, so the printed time stays near 15 even when 64 copies share 32", "p"),
            ("logical processors. The 2N max was 15.08.", "p"),
            ("Q5. outputs/ctxswitch.txt: burn.py delta 7561, sleeper.py delta 1003. The sleeper", "p"),
            ("slept 1000 times, so its switches are close to one per sleep. burn.py stayed busy", "p"),
            ("and was switched by the scheduler. The sleeper switches because it waits.", "p"),
        ], start=0.20)
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("Part B paper: Round Robin and SRTF", "s"),
        ], start=0.98)
        show_image(fig, "b1.2.jpeg", [0.04, 0.50, 0.92, 0.45])
        show_image(fig, "b1.1.jpeg", [0.04, 0.03, 0.92, 0.45])
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("Part C. Memory and paging", "h"),
            ("Reference string and F=3 come from params.txt. Paper photo: photos/c1.jpg.", "p"),
            ("FAULTS FIFO F=3 13     FAULTS FIFO F=4 13", "p"),
            ("FAULTS LRU  F=3 13     FAULTS LRU  F=4 13", "p"),
            ("FAULTS OPT  F=3 10     FAULTS OPT  F=4 9", "p"),
            ("FAULTS CLOCK F=3 13    FAULTS CLOCK F=4 13", "p"),
            ("Paper vs code: c1.jpg counts 13 Clock faults and 13 LRU faults. paging.py matches.", "p"),
            ("Step traces from python paging.py --steps follow the same hits and faults.", "p"),
            ("Belady search, not the textbook string:", "p"),
            ("1 3 5 4 1 3 0 1 2 3 4 0    FIFO F=3 has 9 faults, F=4 has 10 faults.", "p"),
            ("LRU with 3 frames: predicted 13-15 faults. Result: 13. The guess was close.", "p"),
            ("Adding one frame to FIFO: predicted fewer faults. Result: FIFO stayed at 13.", "p"),
            ("Why different: this reference string did not hit Belady's anomaly, and the extra", "p"),
            ("frame did not remove any FIFO fault on these 20 references.", "p"),
            ("Q8. OPT was best: 10 faults with 3 frames, 9 with 4. LRU had 13, so LRU was", "p"),
            ("3 faults worse than OPT at F=3. A real OS cannot use OPT because OPT needs the", "p"),
            ("future reference string, and the OS does not know which page will be used next.", "p"),
        ], start=0.98)
        add_table(
            fig,
            [0.06, 0.50, 0.88, 0.12],
            ["Prediction", "Result", "Why different"],
            [
                ["LRU F=3 about 13-15 faults", "13", "Guess was close"],
                ["Extra FIFO frame helps", "FIFO F=3 13 and F=4 13", "This string did not drop FIFO faults"],
            ],
            fontsize=6.5,
        )
        show_image(fig, "c1.jpg", [0.05, 0.02, 0.90, 0.46])
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("Part C3. First touch", "h"),
            ("touch.py reserves 128 MB with anonymous mmap and writes one byte per 4096-byte page.", "p"),
            ("run 1 first 0.0331 s second 0.0016 s", "p"),
            ("run 2 first 0.0373 s second 0.0014 s", "p"),
            ("run 3 first 0.0368 s second 0.0016 s", "p"),
            ("The first pass is slower in every run.", "p"),
            ("Page faults, PID 21520, Win32_PerfRawData_PerfProc_Process, after all 3 runs:", "p"),
            ("Total page faults: 101877.", "p"),
            ("3 x 32768 = 98304 faults from touching the buffer. Extra: 3573, Python/runtime overhead.", "p"),
            ("Later trace, outputs/touch_trace.txt, PID 12524:", "p"),
        ], start=0.97)
        add_table(
            fig,
            [0.06, 0.62, 0.88, 0.14],
            ["Prediction", "Result", "Why different"],
            [
                ["First pass slower", "run 1: 0.0331 s then 0.0016 s", "First write creates each page"],
                ["About 32768 first-touch faults", "trace pass 1 added 32834 faults", "Small runtime overhead"],
            ],
            fontsize=6.5,
        )
        add_table(
            fig,
            [0.06, 0.42, 0.88, 0.16],
            ["Point", "PageFaultCount", "WorkingSetSize"],
            [
                ["before pass 1", "3858", "15388672"],
                ["after pass 1", "36692", "149614592"],
                ["after pass 2", "36693", "149618688"],
            ],
            fontsize=7.0,
        )
        draw_lines(fig, [
            ("Pass 1 added 32834 faults. Pass 2 added 1 fault. Working set rose after pass 1.", "p"),
            ("Q6. The first pass is slower because the first write to each page makes the OS", "p"),
            ("create the real page. The second pass finds those pages already present.", "p"),
            ("Expected first-pass faults for one run: 128 MB / 4096 = 32768. For 3 runs: 98304.", "p"),
            ("The process counter showed 101877 after the whole program, which is 3573 higher.", "p"),
            ("The first pass cost about 1.01 microseconds per page (0.0331 s / 32768 pages);", "p"),
            ("the second pass about 49 ns per page, roughly 21 times faster.", "p"),
            ("Q7. These are not the same as the simulator faults. paging.py counts a fault when", "p"),
            ("a referenced page is not in the simulated frames. touch.py faults are real OS faults", "p"),
            ("from first touch of anonymous memory. A minor fault is satisfied from RAM, with no", "p"),
            ("disk read. A major fault needs a disk read. The touch.py first pass is mostly minor faults.", "p"),
        ], start=0.40)
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("Part D. Threads, synchronization, deadlock", "h"),
            ("D1 lost increments: predicted 50000-100000. Result: 0 lost in 5 runs, total 600000.", "p"),
            ("Why different: on Python 3.13.3 this short += loop was not interrupted often enough.", "p"),
            ("sys.setswitchinterval(0.000001) still lost 0. Locked run: 600000 in 0.0868 s.", "p"),
            ("Unlocked average time: 0.0281 s. The lock made the run slower, about 3 times.", "p"),
            ("sys.setswitchinterval sets how long a thread may run before the interpreter asks", "p"),
            ("it to release the GIL (default 5 ms). On Python 3.13 the release happens only at", "p"),
            ("check points such as loop back-jumps and calls, not in the middle of counter += 1,", "p"),
            ("so a smaller interval did not expose the race.", "p"),
            ("EXTRA race_probe.py, not a replacement for race.py. sleep(0) between read and write.", "p"),
            ("Probe totals 200000, 200000, 200209, 200168, 200198. Lost 400000, 400000,", "p"),
            ("399791, 399832, 399802. The extra sleep did expose lost updates.", "p"),
            ("D2 fastest buffer: predicted 50 slots. Result: 50 slots 0.0087 s, 5 slots 0.0213 s,", "p"),
            ("1 slot 0.0555 s. Prediction was right. SUM 5446650 EXPECTED 5446650. Each item once.", "p"),
            ("D3. Version 1 printed DEADLOCK. Every fork was held by its own philosopher:", "p"),
            ("fork 0 by 0, fork 1 by 1, fork 2 by 2, fork 3 by 3, fork 4 by 4.", "p"),
            ("Version 2 ran 30 seconds with no DEADLOCK. Eat counts: 944093, 19312811,", "p"),
            ("17336161, 77321578, 11144127.", "p"),
            ("Version 2 is deadlock-free but not fair: eat counts range from 944093 to", "p"),
            ("77321578, so starvation is possible.", "p"),
            ("Q9. Wait-for graph: philosopher i holds left fork i and waits for right fork i+1.", "p"),
            ("That is a cycle: 0 waits for 1, 1 waits for 2, 2 waits for 3, 3 waits for 4, 4 waits for 0.", "p"),
            ("The fix makes every philosopher take the lower-numbered fork first. Philosopher 4", "p"),
            ("then takes fork 0 before fork 4, so the cycle cannot form. This breaks circular wait.", "p"),
        ], start=0.97)
        add_table(
            fig,
            [0.06, 0.42, 0.88, 0.12],
            ["Prediction", "Result", "Why different"],
            [
                ["Lost 50000-100000", "0 lost, total 600000 in 5 runs", "+= loop was not interrupted"],
                ["Fastest buffer 50 slots", "50 slots 0.0087 s", "Guess was right"],
            ],
            fontsize=6.5,
        )
        draw_lines(fig, [
            ("Q10. No lock, 5 runs: every run SUM 5446650, once True, missing 0, duplicate 0.", "p"),
            ("No wrong sum, duplicate, or missing item appeared in those 5 runs.", "p"),
            ("Lock before semaphore wait: after 3 s, 6 threads still alive, produced 5,", "p"),
            ("consumed 0, buf_len 5. The run hung.", "p"),
            ("Q11. One slot was slowest because a producer often found the buffer full and waited.", "p"),
            ("Five slots helped. Fifty slots were fastest because producers and consumers waited less.", "p"),
        ], start=0.40)
        draw_wait_for(fig, [0.08, 0.03, 0.84, 0.18])
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("Part E. Disk scheduling and file I/O", "h"),
            ("Head 163. Requests: 124 158 14 31 191 122 49 48. Cylinders 0..199.", "p"),
            ("FCFS order 124 158 14 31 191 122 49 48     TOTAL FCFS 537", "p"),
            ("SSTF order 158 191 124 122 49 48 31 14     TOTAL SSTF 215", "p"),
            ("SCAN order 191 158 124 122 49 48 31 14     TOTAL SCAN 221", "p"),
            ("CLOOK order 191 14 31 48 49 122 124 158    TOTAL CLOOK 349", "p"),
            ("SCAN movement includes the trip from 191 to 199, then down to request 14.", "p"),
            ("C-LOOK movement includes the jump from 191 to 14.", "p"),
            ("1 MB writes faster than 4 KB: predicted yes. Result: 2378.40 vs 801.00 MB/s, no fsync.", "p"),
            ("fsync 5-10 times slower: predicted yes. One fsync at the end was only about 1.6 to 2.2", "p"),
            ("times slower. fsync after every 4 KB block was 19.86 MB/s, about 40 times slower", "p"),
            ("than the 4 KB write with no fsync. The guess was too small for the per-block case.", "p"),
            ("E2 results below are MB/s and are medians of 3 runs, because fileio.py uses median3.", "p"),
            ("Test file deleted.", "p"),
        ], start=0.97)
        add_table(
            fig,
            [0.06, 0.54, 0.88, 0.12],
            ["Prediction", "Result", "Why different"],
            [
                ["1 MB writes faster than 4 KB", "2378.40 vs 801.00 MB/s, no fsync", "Fewer write calls"],
                ["fsync 5-10 times slower", "end fsync about 1.6-2.2 times; each 4 KB 19.86", "Guess too small for per-block fsync"],
            ],
            fontsize=6.2,
        )
        add_table(
            fig,
            [0.06, 0.30, 0.88, 0.22],
            ["Case", "4 KB", "64 KB", "1 MB"],
            [
                ["write, no fsync", "801.00", "1990.34", "2378.40"],
                ["write, fsync at end", "503.70", "908.33", "1258.77"],
                ["write 2 MB, fsync every 4 KB", "19.86", "-", "-"],
                ["read 1", "2349.99", "-", "-"],
                ["read 2", "2636.74", "-", "-"],
            ],
            fontsize=7.0,
        )
        draw_lines(fig, [
            ("Q12. A write without fsync can look faster than the SSD because write() returns", "p"),
            ("after the data is copied into the OS file cache. The data may still be in RAM.", "p"),
            ("Q13. The second read is faster because the first read left the file in the page cache.", "p"),
            ("It would slow down again if the cache were dropped or the file were read after", "p"),
            ("enough other disk work pushed those pages out.", "p"),
            ("The first read was probably already served from the page cache, because the file", "p"),
            ("had just been written and RAM is 32 GB; the second read was only about 12% faster.", "p"),
            ("A truly cold read would need an empty cache.", "p"),
            ("Q14. This disk is an NVMe SSD, so there is no moving head. SSTF and SCAN still", "p"),
            ("give smaller movement numbers in the simulator, but fileio.py shows that cache and", "p"),
            ("fsync change the real speed much more than request order. Disk scheduling is less", "p"),
            ("useful here than it is for a spinning disk.", "p"),
            ("On an SSD there is no seek cost, but queueing, request merging and sequential", "p"),
            ("vs random access still matter.", "p"),
        ], start=0.28)
        pdf.savefig(fig)
        plt.close(fig)

        fig = new_page()
        draw_lines(fig, [
            ("What surprised me", "h"),
            ("The result I least expected was the race test. I predicted that 3 threads would lose", "p"),
            ("tens of thousands of increments, but all 5 unlocked runs printed 600000, and the", "p"),
            ("retry with a smaller switch interval also lost nothing.", "p"),
            ("I now think the reason is that counter += 1 on this Python build finished too quickly", "p"),
            ("for the other threads to cut in during these runs. The lock still made the program", "p"),
            ("slower, 0.0868 s against an unlocked average of 0.0281 s, so the lock was doing work", "p"),
            ("even though this particular run did not show a wrong total.", "p"),
            ("The extra probe, which writes the counter back after sleep(0), did lose updates.", "p"),
            ("A second surprise was FIFO. I expected a 4th frame to reduce FIFO faults, but both", "p"),
            ("F=3 and F=4 gave 13 faults on my reference string. The Belady search still found a", "p"),
            ("different length-12 string where 4 frames were worse than 3.", "p"),
        ], start=0.95)
        pdf.savefig(fig)
        plt.close(fig)

    print(OUT)


if __name__ == "__main__":
    main()
