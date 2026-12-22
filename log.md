2026-12-17
I set up the repo, ran params.py for ID 240108039, and saved params.txt. Variant is SRTF, Q=3, F=3, buffer 5, file size 256 MB, disk head 163. I also wrote the first predictions and the 7-day plan. The setup itself was straightforward; the useful part was seeing that every later number has to come from params.txt.

2026-12-19
I committed the handwritten Round Robin and SRTF charts as photos/b1.1.jpeg and photos/b1.2.jpeg, because the paper did not fit on one photo. The gate checks a single photos/b1.jpg, so the two files are the Part B hand work. Drawing the charts first made the later scheduler output easier to check.

2026-12-20
I wrote load_params.py and sched.py, then saved outputs/sched.txt. The first sched run failed because params.txt started with a Windows BOM, and reading the file as utf-8-sig fixed the student ID. FCFS, SJF, RR, and SRTF averages matched the paper: RR waiting 26.00 and response 5.67, SRTF waiting 13.00. The branch cursor/sched-from-params was merged back into main.

2026-12-21
I committed photos/c1.jpg, then wrote paging.py and burn.py. LRU and Clock both had 13 faults with 3 frames, the same as the paper. The first Belady search found no string, so the search was widened and now prints 1 3 5 4 1 3 0 1 2 3 4 0, where FIFO has 9 faults with 3 frames and 10 with 4. burn.py ran for 15.00 seconds on this laptop. paging.py and burn.py were committed later the same evening, together with the assignment text and the first log notes.

2026-12-22
I wrote touch.py, race.py, buffer.py, philo.py, disk.py, and fileio.py, and saved each output. touch.py first pass was about 0.03 s and the second pass about 0.0015 s on 128 MB. race.py never lost an update, even after sys.setswitchinterval, and the locked run still reached 600000. buffer.py printed SUM 5446650 EXPECTED 5446650. philo.py printed DEADLOCK with every fork held, then version 2 ran 30 seconds. Disk totals were FCFS 537, SSTF 215, SCAN 221, CLOOK 349. fileio.py showed fsync after every 4 KB block at 19.86 MB/s, much slower than the cached writes, and the test file was deleted. Later I saved the touch.py page-fault reading: PID 21520 showed 101877 faults after 3 runs, against 98304 expected from the buffer. I then wrote report.pdf from the outputs, machine.md, and the paper photos. The multi-copy burn table and the broken-lock trials are still not recorded.

2026-12-22 20:18:08
START earlier this evening, END 20:18. I recorded the missing B3, Q10, and C3 measurements and rebuilt the report from those saved outputs. burn.py copies still printed about 15.00 s because the program stops after 15 wall-clock seconds, and the no-lock buffer still printed the correct SUM in 5 runs. I learned that a printed time near 15 s does not show CPU contention when the program itself waits until 15 seconds have passed. PROBLEM: Get-Counter was too slow for the context-switch count, so the native thread counter was used after a WMI check. LEARNED: taking the buffer Lock before the semaphore wait filled the buffer and hung with 0 items consumed.

2026-12-22 21:01:40
I rebuilt report.pdf with build_report.py using the original photos, including the new photos/a_terminal.png. The report is 6 pages, and the terminal screenshot shows the user name and computer name. The first build failed because reportlab was not installed, so that package was added and the PDF was built again.

2026-12-22 21:06:29
I removed report_v1.pdf and build_report.py after the final report.pdf was already rebuilt. The submitted report stays report.pdf.
