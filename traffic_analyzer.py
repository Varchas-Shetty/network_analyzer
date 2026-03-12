import psutil
import time

old_value = psutil.net_io_counters()

while True:

    time.sleep(1)

    new_value = psutil.net_io_counters()

    bytes_sent = new_value.bytes_sent - old_value.bytes_sent
    bytes_recv = new_value.bytes_recv - old_value.bytes_recv

    print("Upload:", bytes_sent/1024, "KB/s")
    print("Download:", bytes_recv/1024, "KB/s")

    if bytes_recv > 1000000:
        print("⚠ Network Congestion Detected")

    old_value = new_value