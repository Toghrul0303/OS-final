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

2026-12-22 20:18:08
Asked Cursor to finish the final-review gaps without inventing numbers, without editing predictions.md, photos/, params.txt, or params.py, and without changing existing report results.

Phase 1 scripts Cursor generated:
- run_burn_set.py launched 32, then 64, then 64 burn.py copies with half at Windows Idle priority. Raw times are in outputs/burn_table.txt. I checked the summary lines: N avg 15.00, 2N avg 15.01 max 15.08, mixed normal avg 15.00 and idle avg 15.00.
- sleeper.py sleeps 10 ms a thousand times. measure_ctxswitch.py counts thread ContextSwitches with NtQuerySystemInformation because Get-Counter was slow and returned invalid samples. outputs/ctxswitch.txt shows burn delta 7561 and sleeper delta 1003. The native count was checked against WMI on one live PID.
- buffer_nolock.py and buffer_lockfirst.py are copies of buffer.py. outputs/q10_nolock.txt: 5 runs, every SUM 5446650, once True, missing 0, duplicate 0. outputs/q10_lockfirst.txt: after 3 s, 6 threads alive, produced 5, consumed 0, buf_len 5, TIMEOUT.
- touch_trace.py records PageFaultCount and WorkingSetSize before pass 1, after pass 1, and after pass 2. outputs/touch_trace.txt: 3858 / 15388672, then 36692 / 149614592, then 36693 / 149618688. Pass 1 added 32834 faults.
- race_probe.py is an extra run with time.sleep(0) between read and write. outputs/race_probe.txt lost about 400000 on each of 5 runs. race.py results were not replaced.
- OS version, NTFS, and cluster size 4096 were measured with PowerShell and saved in outputs/machine_extra.txt, then copied into machine.md.

Phase 2: Cursor copied report.pdf to report_v1.pdf, wrote report_build.py as the report source, and rebuilt report.pdf. I checked that old AVG, FAULTS, SUM, disk TOTAL, and fileio MB/s values are unchanged, that new numbers match the output files, and that the PDF is 8 pages. photos/ has no terminal username screenshot, so the report says that. predictions.md and photos/ were not edited.

Phase 3: these log notes were updated from the saved outputs and git commits.

2026-12-22 21:01:40
I placed build_report.py and photos/a_terminal.png in the project. I asked Cursor to run python build_report.py, check that the terminal screenshot is in report.pdf, confirm the page count, and update these notes. The rebuilt report.pdf is 6 pages. Page 1 embeds a_terminal.png, and the old note that the terminal screenshot was missing is gone. The photos were read from photos/ at their original pixel sizes. predictions.md and the paper photos were not edited.

2026-12-22 21:06:29
I asked Cursor to remove report_v1.pdf and build_report.py and commit that cleanup. Cursor deleted those two files and added a short note here and in log.md. report.pdf was left unchanged. predictions.md and photos/ were not edited.
