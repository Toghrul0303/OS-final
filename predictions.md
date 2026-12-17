# Predictions (Student ID: 240108039)

## Part A - Machine Profile
- CPU cores: 24 physical cores, 32 logical processors.
- RAM: 32 GB.
- Running processes: Roughly 150-200 processes running right now.
- Page size: 4 KB (4096 bytes).

## Part B - CPU Scheduling
- Lowest average waiting time: SRTF will have the lowest average waiting time because it finishes shorter jobs first.
- Lowest average response time: Round Robin (Q=3) will have the lowest average response time because every job gets CPU time quickly in turns.

## Part C - Memory and Paging
- LRU page faults (F=3): Around 13-15 page faults.
- Adding 1 frame to FIFO: I expect it will help and reduce the number of page faults.

## Part D - Threads, Synchronization and Deadlock
- D1 lost increments: With 3 threads each incrementing 200,000 times, I expect around 50,000-100,000 increments to be lost.
- D2 fastest buffer size: 10*BUF (50 slots) will be the fastest because producers and consumers will wait less often.

## Part E - Disk Scheduling and File I/O
- 4 KB vs 1 MB block writes: Writing with 1 MB blocks will be faster because it requires fewer system calls.
- fsync impact: Writing with fsync will be at least 5-10 times slower than without it.
