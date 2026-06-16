import platform
import os
import subprocess

def beep():
    sys = platform.system()
    if sys == "Windows":
        import winsound
        winsound.Beep(1000, 800)   # freq Hz, duration ms
    elif sys == "Darwin":             # macOS
        os.system("afplay /System/Library/Sounds/Ping.aiff")
    else:                              # Linux
        subprocess.run(
            ["paplay", "/usr/share/sounds/freedesktop/stereo/bell.oga"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
