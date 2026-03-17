import psutil

print("~"*17)
print("СИСТЕМНЫЙ МОНИТОР")
print("~"*17)

cpu = psutil.cpu_percent(interval=1) #для cpu
print(f"CPU {cpu}%")

memory = psutil.virtual_memory() #для ram
ram_percent = memory.percent
ram_used = memory.used // (1024**3)
ram_total = memory.total // (1024**3)
print(f"RAM {ram_used} гб / {ram_total} гб ({ram_percent})")

disk = psutil.disk_usage('C:\\') #для диска #'C:\\' для винды, для линукса лучше исправьте на '/' пожалуйста :_
disk_percent = disk.percent
disk_used = memory.used // (1024**3)
disk_total = memory.total // (1024**3)
print(f"Disk {disk_used} гб / {disk_total} гб ({disk_percent})")