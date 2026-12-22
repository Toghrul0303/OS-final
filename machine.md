# Machine profile

Values below are taken from Task Manager screenshots in `photos/` and from `python --version`.

- Host: LAPTOP-5QPRV49E
- OS: Windows 11
- OS version measured 2026-12-22: Microsoft Windows 11 Home 10.0.26300
  - Source: Get-CimInstance Win32_OperatingSystem, saved in outputs/machine_extra.txt
- File system of C:: NTFS
  - Cluster size: 4096 bytes (Get-Volume AllocationUnitSize)
  - Source: outputs/machine_extra.txt
- CPU: Intel(R) Core(TM) i9-14900HX
  - Base speed: 2.20 GHz
  - Sockets: 1
  - Cores: 24
  - Logical processors: 32
  - Virtualization: Enabled
  - L1 cache: 2.1 MB
  - L2 cache: 32.0 MB
  - L3 cache: 36.0 MB
- RAM: 32.0 GB DDR5
  - Usable: 31.7 GB
  - Speed: 5600 MT/s
  - Slots: 2 of 2 SODIMM
  - Hardware reserved: 292 MB
- Disk: Disk 0 (C:)
  - Model: SKHynix_HFS001TEJ9X115N
  - Capacity: 954 GB
  - Type: SSD (NVMe)
  - System disk: Yes
  - Page file: Yes
- Python: Python 3.13.3

Screenshots:
- `photos/a_cpu.png` — Task Manager, CPU
- `photos/a_mem.png` — Task Manager, Memory
- `photos/a_disk.png` — Task Manager, Disk 0 (C:)
