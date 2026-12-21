**University:** [  ] AzTU      [  ] BANM      [  ] UNEC Course: Operating Systems     Bachelor programme ~~Lecturer: Ph.D.© Mehran Hematyar     mehran@hematyar.net     hematyar.net~~ 

# **FINAL PROJECT** 

## **"Your Machine on the Table": predict it, build it, measure it, defend it** 

Student: _________________________     Group: ________     Student ID: ____________ OS used:  [  ] Windows 10/11     [  ] macOS     [  ] Linux Handed out: ___________     Deadline (day 7, 23:59): ___________ 

**Time:** 7 days. **Workload:** 15-16 hours of individual work, about 2-2.5 hours a day. **Level:** medium to hard. **Language:** Python 3.10 or newer, standard library only. Windows, macOS and Linux are all accepted. 

**The idea.** During the semester you calculated Gantt charts, page faults and head movements on paper. In this project you do it one more time, but differently: first you predict, then you write a small program that does the same work, and then you measure the real thing on your own computer. At the end you know where the textbook and your machine agree, and where they do not. Every number in the project comes from your student ID or from your computer, so no two projects are the same. 

**Topics:** CPU scheduling, memory and page replacement, demand paging, threads, race conditions, semaphores, deadlock, disk scheduling, file I/O and the page cache. 

### **How this project is graded** 

Half of the grade is for what you hand in. The other half is for proving that you understand it. 

|**Part**|**Points**|**Type**|
|---|---|---|
|A. Profile of your machine|4|Deliverable|
|B. CPU scheduling|12|Deliverable|
|C. Memory and paging|12|Deliverable|
|D. Threads, synchronization and deadlock|12|Deliverable|
|E. Disk scheduling and file I/O|6|Deliverable|
|F. Final report|4|Deliverable|
|Live defense (10-12 minutes)|30|Proof|
|Predictions and hand work (paper photos)|10|Proof|
|Git history, daily log, ai_use.md|10|Proof|



**Defense rule:** with less than 12 of 30 points in the defense, the points of Parts A-F are halved. You must be able to explain every line of your code and change it while the lecturer watches. 

**Exact answers:** the simulators in Parts B, C and E have one correct answer for every student ID. The lecturer has a program that calculates them, so your output is compared number by number. Follow the rules in the section "Exact rules" carefully. 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 1 

### **General rules** 

1. Write every use of AI in `ai_use.md` : the date, what you asked, and what you did with the answer. Honest, declared use is not punished. Undeclared use that is found in the defense gives 0 for that part. 

2. Your numbers come from your student ID (Step 0). A project made with numbers of a different ID gets 0 for Parts B-E. 

3. In the defense you get a new ID or a changed parameter and must predict the new result on paper first, then run your program. 

4. Projects with the same code structure will be compared. Both students will be asked to explain the code; the one who cannot explain it loses the points. 

### **Exact rules (read before Parts B, C and E)** 

### **CPU scheduling** 

1. Time is counted in whole units starting at 0. A context switch costs 0. If no job is ready, the CPU is idle. 

2. Ties are broken by the earlier arrival time, then by the smaller job number (P2 before P5). This holds for every algorithm. 

3. Round Robin: the ready queue is first in, first out. When a quantum ends at time t, jobs that arrived at or before t join the queue first, and the job that used its quantum goes to the end after them. A job that finishes early gives the CPU away at once. 

4. Preemptive algorithms (SRTF, preemptive Priority) decide again at every time unit. If a ready job is exactly as good as the running one, the running job keeps the CPU. 

5. Priority: a smaller number means a higher priority. HRRN: response ratio = (waiting time + burst) / burst; the highest ratio runs next, without preemption. 

6. Waiting = turnaround - burst. Turnaround = completion - arrival. Response = first time on the CPU - arrival. Averages are rounded to 2 decimals. 

### **Page replacement** 

7. All frames are empty at the start. Every first load of a page is a page fault. Frames are filled in order: frame 0, 1, 2, ... 

8. OPT: replace the page whose next use is farthest away. If several pages are never used again, replace the one that was loaded earliest. 

9. Clock: the hand starts at frame 0. A loaded page gets R = 1 and the hand moves to the next frame. On a hit only R becomes 1, the hand does not move. On a fault with full frames: while R = 1 at the hand, set R = 0 and move on; replace the first page with R = 0, set its R = 1 and move the hand one frame. 

### **Disk scheduling** (cylinders 0-199) 

10. SSTF: on a tie, go to the lower cylinder. SCAN: move toward 199 first, go all the way to 199, then turn and serve the rest down to the lowest request. C-LOOK: move up serving requests up to the highest one, jump to the lowest waiting request (the jump counts as head movement) and continue up. 

11. A request equal to the current head position is served at once with 0 movement. Head movement is the sum of all distances. 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 2 

### **Plan for the 7 days** 

Commit at least once on at least 5 of the 7 days; at least 15 commits in total. Start every commit message with the day, for example `day3: LRU works, Clock still wrong` . Write `log.md` every day you work. 

|**Day**|**Work**|**Hours**|**Part**|
|---|---|---|---|
|1|Setup,params,profile ofyour machine,predictions for B|2|Step0, A|
|2|Hand Gantt charts, sched.py, real CPU test|2.5|B|
|3|Handpage tables,paging.py,predictions for C3|2.5|C|
|4|First-touch experiment, race condition|2.5|C, D|
|5|Bounded buffer, dining philosophers|2.5|D|
|6|Disk scheduling, file I/O experiment|2|E|
|7|Report, checkingeverything,preparingfor the defense|1.5-2|F|



**log.md** for every working day: date, start and end time, what you did, one problem you had and how you solved it (or did not), one thing you learned. Three sentences of your own are enough. A log that is written on day 7 for all days is easy to see and gets 0. 

### **Step 0. Setup and your personal numbers (30 minutes)** 

Make a folder `osfinal-<your ID>` , start a Git repository in it, and create the empty files `log.md` , `predictions.md` and `ai_use.md` . Save the script below as `params.py` (the same file is attached in Google Classroom) and run it with your own ID. Save the output in `params.txt` and commit. 

```
# params.py - OS Final Project, personal parameters
# usage:  python params.py <student ID>
import hashlib, sys
```

```
sid = sys.argv[1] if len(sys.argv) > 1 else input("ID: ")
sid = sid.strip().upper()
h1 = hashlib.sha256(("OSFINAL-2026:" + sid).encode()).digest()
h2 = hashlib.sha256(h1).digest()
```

```
V = h1[0] % 4 + 1                  # scheduling variant
Q = h1[1] % 4 + 2                  # RR quantum 2..5
FR = h1[2] % 3 + 3                 # frames 3..5
BUF = h1[3] % 6 + 3                # buffer slots 3..8
PROD = h1[4] % 3 + 2               # producers 2..4
CONS = h1[5] % 2 + 2               # consumers 2..3
K = 2000 + (h1[6] % 31) * 100      # items 2000..5000
SMB = 64 * (h1[7] % 4 + 1)         # file size MB
HEAD = h1[8] % 200                 # disk head start
jobs = []
for i in range(6):
    a, b, c = h1[9 + 3*i: 12 + 3*i]
    arr = 0 if i == 0 else a % 9
    jobs.append((f"P{i+1}", arr, b % 11 + 2, c % 5 + 1))
ref = [x % 8 for x in h2[:20]]
disk = [x % 200 for x in h2[20:28]]
fourth = {1: "SRTF", 2: "Priority (preemptive)",
          3: "Priority (non-preemptive)", 4: "HRRN"}
print("Student ID     :", sid)
print("Variant V      :", V, "->", fourth[V])
```

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 3 

```
print("RR quantum Q   :", Q)
print("Jobs (name, arrival, burst, priority):")
for j in jobs:
    print("   ", *j)
print("Frames F       :", FR)
print("Reference str  :", " ".join(map(str, ref)))
print("Buffer slots   :", BUF, " producers:", PROD,
      " consumers:", CONS, " items K:", K)
print("File size      :", SMB, "MB")
print("Disk head      :", HEAD, " cylinders 0..199")
print("Disk requests  :", " ".join(map(str, disk)))
```

**Every program you write must print this first line:** `ID=<your ID> HOST=<computer name> TIME=<date and time>` . Find out how to get the computer name in Python. 

**Required output lines.** The lecturer checks results by searching for these lines, so print them exactly like this (one line per algorithm): 

```
AVG <alg> W=<x.xx> TAT=<x.xx> R=<x.xx>     # sched.py
FAULTS <alg> F=<frames> <count>            # paging.py
TOTAL <alg> <movement>                     # disk.py
SUM <your sum> EXPECTED <correct sum>      # buffer.py
```

Names to use for <alg>: FCFS, SJF, RR, SRTF, PRIO-P, PRIO-NP, HRRN, FIFO, LRU, OPT, CLOCK, SSTF, SCAN, CLOOK. 

### **Part A. Profile of your machine (1 hour)** 

- _Goal: you can describe the computer you work on with real numbers, not with guesses._ 

**_Think first:_** before you look, write in `predictions.md` your guess for: number of CPU cores, RAM, how many processes are running now, and the page size. 

**Your turn (no commands given):** find these values on your own OS and write them in `machine.md` together with the command or tool you used: OS name and version; CPU model, physical cores and logical processors; total and free RAM; the page size; the number of running processes and threads; the file system type of your main disk and its cluster / block size; the time the computer last started. 

Take one screenshot of a terminal where your user name and the computer name are visible, and one of Task Manager / Activity Monitor / `top` . The values in `machine.md` must agree with the screenshots and with the HOST line of your programs. 

- **Q1.** Which of your guesses was furthest from the truth? Why do you think you guessed wrong? 

- **Q2.** Your machine has a number of logical processors. How many jobs of Part B could really run at the same time on it, and why does a single CPU scheduler still make sense? 

### **Part B. CPU scheduling (3 hours)** 

_Goal: you can choose a scheduling algorithm for a workload and prove the choice with numbers._ **_Think first:_** before calculating anything, write in `predictions.md` which of your four algorithms will have the lowest average waiting time and which the lowest average response time. Commit. 

**B1. On paper.** With your 6 jobs, draw by hand the Gantt charts of Round Robin (your Q) and of your variant algorithm (V). Write the waiting, turnaround and response time of every job and the averages. Write your student ID on the paper, take a photo, save it as `photos/b1.jpg` and commit it **before** you start `sched.py` . 

**B2. sched.py.** Write a simulator for FCFS, SJF (non-preemptive), Round Robin and your variant algorithm. It reads the jobs from `params.txt` (not typed into the code) and prints for every algorithm a text Gantt chart such as `|P1 0-5 |P3 5-7 |...` and the required AVG line. If the 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 4 

program and your paper disagree, find the mistake and write in the report who was wrong and why. Do not change the paper photo. 

**B3. The real scheduler.** Write `burn.py` that only calculates for about 15 seconds and prints how long it took. Start as many copies at the same time as you have logical processors, then twice as many, then twice as many again with half of them at the lowest priority of your OS. Record the times in a table. 

**Your turn (no commands given):** find how to start a process with the lowest priority on your OS, and how to count the context switches of a running process. Count them for `burn.py` and for a program that sleeps 10 ms a thousand times. 

- **Q3.** Which algorithm had the lowest average waiting time and which the lowest response time for your jobs? Why are they not the same algorithm? 

- **Q4.** In B3, did the low priority copies finish later? By how much? Did twice as many copies take twice as long? Explain with the number of logical processors. 

- **Q5.** Why does the sleeping program have a different kind of context switches from `burn.py` ? 

### **Part C. Memory and paging (3 hours)** 

_Goal: you can explain every page fault, both in a simulator and in a real process._ 

**_Think first:_** before simulating, write in `predictions.md` the number of page faults you expect for LRU with F frames, and whether adding one frame will help FIFO. 

**C1. On paper.** With your reference string and F frames, fill in the frames step by step for LRU and for Clock (show the R bits and the hand). Count the faults. Photo `photos/c1.jpg` , commit before `paging.py` . 

**C2. paging.py.** Simulate FIFO, LRU, OPT and Clock for F and for F + 1 frames on your reference string (read from `params.txt` ) and print the required FAULTS lines. Add an option that prints the frames after every step, so you can compare with your paper. Then find any reference string of length 12 where FIFO has more faults with 4 frames than with 3 (write a small search, do not copy the textbook string) and print it. 

**C3. First touch.** Write `touch.py` that reserves S/2 MB of memory with the `mmap` module (anonymous memory, not a file), then writes one byte into every page (use your page size from Part A) and measures the time. Then it does exactly the same pass a second time. Run it 3 times. 

**Your turn (no commands given):** find a tool on your OS that shows the page faults of a process (Windows: a column in Task Manager or a PowerShell property; macOS and Linux: a `time` option or a `ps` field). Record the page faults and the memory used by touch.py before the first pass, after the first pass and after the second pass. 

- **Q6.** Why is the first pass slower than the second? How many page faults did you expect for the first pass (calculate it from S and the page size), and how many did you see? 

- **Q7.** Are these page faults the same kind as the faults in your simulator? What is the difference between a minor and a major page fault? 

- **Q8.** Which algorithm was best for your string, and how far was LRU from OPT? Why can a real OS not use OPT? 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 5 

### **Part D. Threads, synchronization and deadlock (3.5 hours)** 

_Goal: you can show a race condition and a deadlock on purpose, and remove them with the right tool._ 

**_Think first:_** before running D1, write how many increments you expect to be lost. Before D2, write which buffer size will be fastest. 

**D1. Race.** Write `race.py` : PROD threads each add 1 to a shared global counter 200,000 times with `counter += 1` . Run it 5 times and record the results. If you never lose an update, look at `sys.setswitchinterval` and explain in the report what it changes. Then fix it with a `threading.Lock` and measure how much slower it is. 

**D2. Bounded buffer.** Write `buffer.py` with PROD producer threads, CONS consumer threads and a buffer of BUF slots (your numbers). Producer j makes the items j, j + PROD, j + 2·PROD, ... up to K, so all items 1..K are made exactly once. Consumers add up what they take. Use two `threading.Semaphore` objects and one `Lock` , no `queue.Queue` . At the end print the required SUM line and check that every item was consumed exactly once. Measure the time with 1 slot, with BUF slots and with 10·BUF slots. 

**D3. Dining philosophers.** Write `philo.py` with 5 philosophers. Version 1: everyone takes the left fork, waits 0.1 s, then takes the right fork, so it must hang. Add a watchdog thread that prints `DEADLOCK` with the state of all forks when nobody has eaten for 3 seconds. Version 2: fix it with a rule of your choice and show 30 seconds without a deadlock and how many times each philosopher ate. 

- **Q9.** Draw the wait-for graph of your deadlock in D3. Which of the four Coffman conditions does your fix break? 

- **Q10.** In D2, what goes wrong if you remove the Lock? If you take the Lock before waiting on the semaphore? Try it and describe what you saw. 

- **Q11.** Explain your timing results for 1, BUF and 10·BUF slots. 

### **Part E. Disk scheduling and file I/O (2 hours)** 

_Goal: you know how the OS hides slow storage, and when it cannot._ 

**_Think first:_** before E2, write which will be faster: writing with 4 KB blocks or with 1 MB blocks, and how much slower you expect fsync to be. 

**E1. disk.py.** Simulate FCFS, SSTF, SCAN and C-LOOK with your head position and requests and print the order of service and the required TOTAL lines. 

**E2. fileio.py.** Measure on your own disk (median of 3 runs each): 

1. writing an S MB file with block sizes 4 KB, 64 KB and 1 MB, without fsync; 

2. the same three, with one `os.fsync` at the end; 

3. writing only 2 MB with 4 KB blocks and `os.fsync` after every block; 

4. reading the S MB file twice in a row (the second read right after the first). 

Give every result in MB/s in one table. Delete the test files at the end. 

- **Q12.** Why can writing without fsync be faster than your disk really is? Where is the data at that moment? 

**Q13.** Why is the second read faster? What would make it slow again? 

- **Q14.** SSD drives have no moving head. Is disk scheduling still useful for them? Use your E1 results and what you learned in E2. 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 6 

### **Part F. Final report (1.5 hours)** 

`report.pdf` , at most 10 pages. For every part: a small table **prediction / result / why different** , the answers to the questions, and the important screenshots. End with one page "What surprised me": the one result you least expected, and what you now think the reason is. A short report with your own numbers is better than a long general one. 

### **The defense (10-12 minutes, in the next class)** 

Bring your laptop with the project ready to run. You will be asked to: 

1. run `params.py` with a new ID or change one parameter (Q, frames, head position, buffer size), predict the new result on paper, then run your program; 

2. explain a line of your code chosen by the lecturer and what happens if it is removed or changed; 

3. explain one of your own measured numbers (why it is this big, why it changed). 

Nothing needs to be learned by heart. 

### **What to submit** 

One archive `FINAL_<Surname>_<ID>.zip` uploaded to Google Classroom, with the whole folder **including the hidden** `.git` folder **:** 

1. params.py, params.txt, machine.md, predictions.md, log.md, ai_use.md; 

2. all programs of Parts B-E and a text file with the output of every program; 

3. the folder photos (b1.jpg, c1.jpg and screenshots); 

4. report.pdf. 

Submissions close automatically at the deadline in Google Classroom. A late project cannot be uploaded, so upload what you have before the end of day 7. Questions: mehran@hematyar.net. 

Operating Systems - Final Project     Ph.D.© Mehran Hematyar     hematyar.net     page 7 

