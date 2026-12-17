# 7-day plan

Student ID 240108039. Days run from 2026-12-17 (day 1) through 2026-12-23 (day 7). This file is the schedule only. It does not contain simulator code. `predictions.md` and anything under `photos/` stay as you created them.

Personal numbers are read from `params.txt` by the programs. They are never typed into the code.

## Already done (2026-12-17)

Two commits exist: `day1: setup folder, params.py and params.txt` and `day1: add initial predictions`. `log.md` and `ai_use.md` are still empty. Gates are closed: `git log -- photos/b1.jpg` and `git log -- photos/c1.jpg` are empty, so `sched.py` and `paging.py` must not be created until you commit those photos.

Personal numbers, all read later from `params.txt`:

- ID `240108039`, variant V=1 so the fourth scheduler is **SRTF**, Q=3, F=3
- Jobs: P1 (0, 10, pri 5), P2 (6, 4, 2), P3 (1, 11, 1), P4 (7, 9, 1), P5 (6, 5, 2), P6 (6, 7, 1)
- Reference string: `7 3 6 3 0 3 3 1 4 4 5 6 0 5 7 3 1 1 6 6`
- Buffer: BUF=5, PROD=3, CONS=3, K=3300. Expected item sum is `K*(K+1)/2` = **5446650**
- File size S=256 MB, disk head 163, requests `124 158 14 31 191 122 49 48` (cylinders 0..199)

Zip name: `FINAL_Mammadli_240108039.zip`.

Every program, when it is written later, prints this first:

`ID=240108039 HOST=<socket.gethostname()> TIME=<YYYY-MM-DD HH:MM:SS>`

A small `load_params.py` (day 2) will parse `params.txt` so every later program shares one reader. Simulator numeric answers are not written in this plan. You compute them on paper first.

```mermaid
flowchart LR
  b1["photos/b1.jpg committed"] --> sched["sched.py"]
  c1["photos/c1.jpg committed"] --> paging["paging.py"]
```

## Day 1 — 2026-12-17 — about 2 hours (about 1.5 h left)

Setup and Part B predictions are committed. Remaining work is Part A.

Tasks:

- You find the real machine numbers with no commands supplied in this plan: OS name and version, CPU model, physical cores, logical processors, total and free RAM, page size, running processes and threads, main-disk file system and cluster size, last boot time.
- You write those values and the command or tool you used into `machine.md`.
- You take two screenshots into `photos/`: a terminal where your user name and computer name are visible, and Task Manager. `machine.md` must match both screenshots and the later HOST line.
- Compare with the guesses already in `predictions.md`. Do not change those guesses.
- When you say "end of day", today's `log.md` and `ai_use.md` entries are appended from `git status`, `git log --oneline -10`, and `Get-Date`. `log.md` gets 2-3 plain sentences: what was done, one problem or fix if there was one, and one thing learned. No placeholders.

Files: `machine.md` (you), `photos/` screenshots (you), `PLAN.md` (this file).

Expected output lines: none. Simulators do not exist yet. `params.txt` is already the Step 0 printout.

Commit checkpoints:

- `day1: machine profile and screenshots`
- `day1: add the 7-day plan`

You do yourself: every Part A command, both screenshots, `machine.md` wording, and Q1 and Q2 notes in your own words (final answers go in the report on day 7). Say "end of day" when you stop so today's short log entry is written from the commits and the chat. Do not edit `predictions.md` after you have seen the real numbers.

## Day 2 — 2026-12-18 — 2.5 hours — Part B

Tasks, in this order:

- On paper, Gantt charts for Round Robin with Q=3 and for SRTF. For every job write waiting, turnaround, and response, then the three averages to 2 decimals. Rules: time starts at 0; context switch costs 0; CPU idles if nobody is ready; ties go to earlier arrival, then smaller job number (P2 before P5); RR at time t puts jobs that arrived at or before t into the queue before the job that just used its quantum; SRTF decides every time unit and the running job keeps the CPU on a tie. Waiting = turnaround − burst. Turnaround = completion − arrival. Response = first time on the CPU − arrival.
- Write your student ID on the paper. Photo as `photos/b1.jpg`. Commit it. Only then may `sched.py` be created. Check with `git log -- photos/b1.jpg`.
- `load_params.py`, then `sched.py` one function at a time: FCFS, non-preemptive SJF, RR, SRTF. Text Gantt like `|P1 0-5 |P3 5-7 |...` plus one AVG line per algorithm. If paper and program disagree, record who was wrong in notes for the report. Do not replace the photo.
- `burn.py`: about 15 seconds of calculation, print how long it took. You start as many copies as you have logical processors, then twice that, then twice again with half of them at the lowest OS priority. You also count context switches for `burn.py` and for a program that sleeps 10 ms a thousand times.

Files: `photos/b1.jpg` (you), `load_params.py`, `sched.py`, `burn.py`, `outputs/sched.txt`, `outputs/burn.txt`.

Expected lines from `sched.py` (numbers only after your paper and the program agree):

- `ID=240108039 HOST=<name> TIME=<date time>`
- one Gantt line per algorithm
- `AVG FCFS W=<x.xx> TAT=<x.xx> R=<x.xx>`
- `AVG SJF W=<x.xx> TAT=<x.xx> R=<x.xx>`
- `AVG RR W=<x.xx> TAT=<x.xx> R=<x.xx>`
- `AVG SRTF W=<x.xx> TAT=<x.xx> R=<x.xx>`

`burn.py` prints the same ID line, then the elapsed seconds. No AVG line.

Commit checkpoints:

- `day2: commit handwritten RR and SRTF Gantt photo`
- `day2: read jobs and Q from params.txt`
- `day2: FCFS and SJF averages`
- `day2: Round Robin uses Q from params`
- `day2: SRTF Gantt chart and AVG lines`
- `day2: burn.py for the real CPU test`

You do yourself: the handwritten charts and photo, the commit of `b1.jpg` before any scheduler code, running the priority and context-switch experiments, the timing table, Q3–Q5 notes. Priority-P, Priority-NP, and HRRN are not required for this ID; they wait until day 7 so a new ID in the defense still works.

## Day 3 — 2026-12-19 — 2.5 hours — Part C1 and C2

Tasks:

- On paper, F=3 frames, reference string from params. Fill LRU step by step, and Clock with R bits and the hand. Hand starts at frame 0. A hit only sets R=1 and does not move the hand. Count faults. Student ID on the paper. Photo `photos/c1.jpg`, commit, then check `git log -- photos/c1.jpg` before creating `paging.py`.
- You append, in your own words, a C3 prediction to `predictions.md`: which pass of the first-touch experiment will be slower, and how many faults you expect on the first pass from `(S/2 MB) / page size`. Commit that before day 4 runs `touch.py`.
- `paging.py`: FIFO, LRU, OPT, Clock for F and for F+1. OPT ties replace the page loaded earliest. Optional step print so you can match the paper. Then a small search for any length-12 reference string where FIFO has more faults with 4 frames than with 3. Do not use a textbook string.

Files: `photos/c1.jpg` (you), `paging.py`, `outputs/paging.txt`. Your extra sentences in `predictions.md`.

Expected lines (eight fault lines, plus the length-12 string the search finds):

- `FAULTS FIFO F=3 <count>`
- `FAULTS LRU F=3 <count>`
- `FAULTS OPT F=3 <count>`
- `FAULTS CLOCK F=3 <count>`
- `FAULTS FIFO F=4 <count>`
- `FAULTS LRU F=4 <count>`
- `FAULTS OPT F=4 <count>`
- `FAULTS CLOCK F=4 <count>`

Commit checkpoints:

- `day3: commit handwritten LRU and Clock photo`
- `day3: FIFO and LRU fault counts`
- `day3: OPT and Clock for F and F+1`
- `day3: search a FIFO Belady string of length 12`

You do yourself: the frame tables, the photo, the C3 prediction sentences, Q8 notes (best algorithm, how far LRU is from OPT, why a real OS cannot use OPT).

## Day 4 — 2026-12-20 — 2.5 hours — Part C3 and D1

Tasks:

- `touch.py`: `mmap` anonymous memory of S/2 MB (128 MB), not a file. Write one byte every page, using the page size you measured in Part A. Time that pass, repeat the same pass, run the whole program 3 times.
- You record page faults and memory of `touch.py` before the first pass, after the first pass, and after the second pass, with a Windows tool you find yourself.
- `race.py`: PROD=3 threads, each does `counter += 1` 200,000 times. Run 5 times and record the totals. If no update is lost, try `sys.setswitchinterval` and write what it changes. Then protect the counter with one `threading.Lock` and measure the slowdown.

Files: `touch.py`, `race.py`, `outputs/touch.txt`, `outputs/race.txt`, plus your measurement notes.

Expected lines: ID line first on both programs. `touch.py` prints the two pass times. `race.py` prints the five unlocked totals, then the locked total (must be 600000) and both timings. No FAULTS line; real faults go in your notes.

Commit checkpoints:

- `day4: first-touch timing with mmap`
- `day4: race without a lock, then with a lock`

You do yourself: the three `touch.py` runs, the page-fault tool and the three snapshots, the five race runs, Q6 and Q7 notes. Leave the day-1 and day-3 prediction sentences as they are.

## Day 5 — 2026-12-21 — 2.5 hours — Part D2 and D3

Tasks:

- `buffer.py`: PROD producers, CONS consumers, BUF slots, all from params. Producer j emits `j, j+PROD, j+2*PROD, ...` up to K so items 1..K appear once. Consumers add what they take. Two `threading.Semaphore` objects and one `Lock`. No `queue.Queue`. Print the SUM line. Time 1 slot, BUF slots, and 10*BUF slots.
- You try, as separate experiments, removing the Lock, and taking the Lock before waiting on a semaphore. Describe what you saw for Q10.
- `philo.py`, 5 philosophers. Version 1: left fork, sleep 0.1 s, right fork, so it hangs. A watchdog prints `DEADLOCK` and the state of every fork after 3 seconds with nobody eating. Version 2: a rule you choose, 30 seconds with no deadlock, and how many times each philosopher ate.
- You draw the wait-for graph for Q9 and name which Coffman condition your fix breaks.

Files: `buffer.py`, `philo.py`, `outputs/buffer.txt`, `outputs/philo.txt`, your graph (photo in `photos/` if you want it in the report).

Expected lines:

- `SUM 5446650 EXPECTED 5446650`
- watchdog: `DEADLOCK` plus fork states
- version 2: eat counts, and no `DEADLOCK` during the 30 second run

Commit checkpoints:

- `day5: bounded buffer SUM matches 1 through K`
- `day5: philosophers deadlock, then the fix`

You do yourself: the broken-lock trials, the wait-for graph, Q9–Q11 wording, and confirming every item was consumed once.

## Day 6 — 2026-12-22 — 2 hours — Part E

Tasks:

- `disk.py`: FCFS, SSTF, SCAN, C-LOOK from head and requests in params. Print service order and TOTAL lines. SSTF ties go to the lower cylinder. SCAN moves toward 199 first, goes all the way to 199, then serves downward. C-LOOK serves upward to the highest waiting request, jumps to the lowest waiting request (the jump counts), then continues upward. A request on the current head costs 0. Movement is the sum of distances.
- `fileio.py` on your disk, median of 3 runs, results in MB/s: write S MB with 4 KB, 64 KB, and 1 MB blocks and no fsync; the same three with one `os.fsync` at the end; write only 2 MB with 4 KB blocks and `os.fsync` after every block; read the S MB file twice in a row. Delete the test files at the end.
- 256 MB written many times will take real time. Start this block early in the 2 hours.

Files: `disk.py`, `fileio.py`, `outputs/disk.txt`, `outputs/fileio.txt`, one MB/s table in your notes for the report.

Expected lines:

- `TOTAL FCFS <movement>`
- `TOTAL SSTF <movement>`
- `TOTAL SCAN <movement>`
- `TOTAL CLOOK <movement>`

`fileio.py` prints the ID line and one MB/s figure per case. No TOTAL line.

Commit checkpoints:

- `day6: disk service order and TOTAL lines`
- `day6: file I/O speeds and cleanup`

You do yourself: running the disk benchmark, the MB/s table, deleting leftovers, Q12–Q14 notes. Your E predictions stay as already committed.

## Day 7 — 2026-12-23 — 1.5 to 2 hours — Part F and defense

Tasks:

- Add the other three schedulers (PRIO-P, PRIO-NP, HRRN), chosen by V from params, so a new student ID in the defense still prints the right AVG name. This ID still submits SRTF.
- Re-run every program and refresh `outputs/*.txt`.
- `report.pdf`, at most 10 pages. For each part: a small prediction / result / why-different table, your Q1–Q14 answers, and the important screenshots. Last page: "What surprised me".
- Build the zip. Upload before 23:59. A late upload is impossible.
- Count commits: at least 15 total, on at least 5 different days. This schedule lands well above that if the checkpoints above are kept. Messages always start with `dayN:`.

Files: `report.pdf`, updated `outputs/`, the zip. Say "end of day" that day so only today's 2-3 sentence log entry is written. Do not backfill all seven days in one sitting.

Commit checkpoints:

- `day7: priority and HRRN follow V from params`
- `day7: save output of every program`
- `day7: final report`

You do yourself: every report sentence, Q1–Q14, and the surprise page.

## Zip checklist

Archive name: `FINAL_Mammadli_240108039.zip`. Zip the whole project folder so the hidden `.git` directory is inside. On Windows, confirm `.git` is in the archive before you upload.

Inside the folder:

- `params.py`, `params.txt`, `machine.md`, `predictions.md`, `log.md`, `ai_use.md`
- Programs: `load_params.py`, `sched.py`, `burn.py`, `paging.py`, `touch.py`, `race.py`, `buffer.py`, `philo.py`, `disk.py`, `fileio.py`
- A text file of each program's output under `outputs/`
- `photos/b1.jpg`, `photos/c1.jpg`, and the Part A screenshots (terminal user+host, Task Manager)
- `report.pdf`
- `PLAN.md` may stay in the folder; it is not a required grader file

Before upload, search the output files for `AVG` , `FAULTS` , `TOTAL` , and `SUM`  and check the ID line on every program. Paper photos must still be the originals.

## Defense prep

Practice on paper first, then run. Change one thing at a time in `params.txt` (or pass a new ID to `params.py` and save a temporary params file). Put the original `params.txt` back when you finish.

- Q: change 3 to 2 or 4. Predict only RR waiting, turnaround, and response on paper. Then run `sched.py` and compare the `AVG RR` line.
- Frames: change 3 to 4. Predict FIFO and LRU fault counts for your reference string. Then compare `FAULTS FIFO` and `FAULTS LRU`.
- Head: change 163 to another cylinder, for example 50. Predict SSTF and SCAN movement, including the SCAN trip to 199. Then compare `TOTAL SSTF` and `TOTAL SCAN`.
- Buffer: change 5 to 1. Predict that `SUM` stays 5446650 because items 1..K did not change, and predict whether the run gets slower. Then run `buffer.py`.
- New ID: run `params.py` with an ID the lecturer might invent, read V, Q, jobs, frames, head, and buffer from the new printout, predict one algorithm on paper, then run the matching program.
- For each file, practice three "what if this line is removed or changed" questions out loud. Those questions are written when the code exists, against the real lines, not in advance.
- Pick one measured number (burn time, touch faults, or fsync MB/s) and explain why it is that large and what would change it.

## How later coding sessions work

One function at a time, short comments, simple code. After each new file: a line-by-line explanation in simple words and three change/remove questions. `predictions.md` and `photos/` are never edited by the assistant. `sched.py` starts only after `b1.jpg` is in git. `paging.py` starts only after `c1.jpg` is in git. When you say "end of day": run `git status`, `git log --oneline -10`, and `Get-Date`; append a short honest prompt summary and the files touched to `ai_use.md`; append a plain 2-3 sentence `log.md` entry from today's commits and the chat (what was done, one problem or fix if one happened, one thing learned). No placeholders. Do not edit `predictions.md` or anything in `photos/`.
