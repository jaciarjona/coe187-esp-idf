"""PC program: shows the ESP32 IR sensor reading live in this window.

Run:  python pc_monitor.py 192.168.1.50
(use the IP address printed by the ESP32 in the serial monitor)
Stop: press Ctrl+C
"""
import sys
import time
import urllib.request

if len(sys.argv) != 2:
    print("Usage: python pc_monitor.py <ESP32_IP>")
    sys.exit(1)

url = "http://" + sys.argv[1] + "/data"
print("Reading from", url, "(Ctrl+C to stop)\n")

last = None
while True:
    try:
        with urllib.request.urlopen(url, timeout=2) as reply:
            state = reply.read().decode().strip()
    except Exception:
        state = "NO CONNECTION"

    stamp = time.strftime("%H:%M:%S")
    marker = "!!!" if state == "OBSTACLE" else "   "
    print(f"[{stamp}] {marker} IR sensor: {state}")
    if last is not None and state != last:
        print("           -> changed!")
    last = state
    time.sleep(1)
