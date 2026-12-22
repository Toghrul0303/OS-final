2026-12-17
Asked Cursor to read the assignment, params.txt, and the project rules, then write PLAN.md only. No simulator code that day. I wrote the predictions myself. Files from that day: params.py, params.txt, predictions.md, PLAN.md.

2026-12-19
I drew the Round Robin and SRTF Gantt charts and committed the photos. Cursor was not used to draw them.

2026-12-20
Asked Cursor to treat b1.1.jpeg and b1.2.jpeg as the open Part B gate, write load_params.py and sched.py, run sched.py, and save outputs/sched.txt. I checked the RR and SRTF charts and averages against the two photos. They matched. The first run failed on the BOM in params.txt; the fix was utf-8-sig in load_params.py. Later I asked Cursor to commit those files and merge the branch into main.

2026-12-21
Asked Cursor to commit photos/c1.jpg, then write paging.py and burn.py and save their outputs. I checked LRU and Clock against c1.jpg: both 13 faults, same as the paper. The first Belady search printed none found; the search was changed and the new string was checked by counting FIFO faults with 3 and 4 frames. burn.py was run once on this machine and printed 15.00 seconds. I later asked Cursor to commit all of those files.

2026-12-22
Asked Cursor to finish the remaining programs on main: touch.py, philo.py, the producer-consumer program, disk.py, and fileio.py, with a commit after each step and a push at the end. race.py was added too, because Part D requires it. Checks: touch.py first pass slower than the second; buffer SUM 5446650; philo printed DEADLOCK and then ran 30 seconds; disk TOTAL lines checked by adding the head movements; fileio.py printed MB/s and deleted the test file. race.py did not lose updates on this machine, so that result stays as measured. I also asked for fuller notes in log.md and ai_use.md. predictions.md and photos/ were not edited.

Later I recorded the touch.py page-fault count myself: PID 21520, 101877 faults after 3 runs. I asked Cursor to save that note, compile report.pdf from the verified outputs, machine.md, the paper photos, and the Part A screenshots, then update log.md and ai_use.md. The report compares sched.py with b1.1.jpeg and b1.2.jpeg, and paging.py with c1.jpg. It does not invent the missing B3 timings or Q10 trials. predictions.md and photos/ were not edited.
