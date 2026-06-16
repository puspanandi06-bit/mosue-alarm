import os, time
from config import VERSION

class Dashboard:
    def __init__(self):
        self.armed       = False
        self.alerts      = 0
        self.start_time  = time.time()
        self.last_event  = "—"
        self.log_lines   = []

    def _clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def render(self):
        self._clear()
        uptime = int(time.time() - self.start_time)
        status = "[ ARMED   ]" if self.armed else "[ DISARMED]"
        print(f"  Mouse Alarm  v{VERSION}")
        print("  " + "─" * 36)
        print(f"  Status   {status}")
        print(f"  Alerts   {self.alerts}")
        print(f"  Uptime   {uptime}s")
        print(f"  Last     {self.last_event}")
        print("  " + "─" * 36)
        print("  [click] ARM/DISARM     [Ctrl+C] quit\n")
        for line in self.log_lines[-5:]:  # last 5 events
            print(f"  {line}")
    def log(self, msg):
        ts = time.strftime("%H:%M:%S")
        entry = f"[{ts}] {msg}"
        self.log_lines.append(entry)
        self.last_event = entry
        with open("alarm_log.txt", "a") as f:
            f.write(entry + "\n")
        self.render()
        