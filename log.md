2026-12-20 23:36
I wrote load_params.py and sched.py, saved the output, and committed that work on main. The first run failed because params.txt started with a BOM, and reading it as utf-8-sig fixed the student ID. The scheduler averages matched my handwritten Round Robin and SRTF charts.

2026-12-21 18:59
I committed the Clock and LRU photo, then wrote paging.py and burn.py and saved their output. The first Belady search found no string, so the search was widened and now prints one where FIFO has more faults with 4 frames than with 3. LRU and Clock both had 13 faults, the same as my paper.

