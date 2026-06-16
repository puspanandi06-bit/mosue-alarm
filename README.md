# Mouse Alarm

> A motion-triggered alarm built from a salvaged mouse PCB and 80 lines of Python. No extra hardware. No microcontroller. Just a USB port.

## How it works

Every USB mouse continuously streams XY position deltas to the OS — even when sitting still on a desk. This script taps into that stream via Python. When armed, any movement above a configurable threshold (a nudge, a vibration, someone picking it up) fires an audio alarm and logs the event.

No custom firmware. No soldering. The mouse PCB is the sensor.

## Setup

```bash
git clone https://github.com/puspanandi06-bit/mosue-alarm.git
cd mouse-alarm
pip install -r requirements.txt
```

## Run

```bash
python alarm.py
```

## Usage

| Action | Effect |
|---|---|
| Click mouse button | ARM / DISARM toggle |
| Nudge / tap the PCB | Triggers alarm (when armed) |
| Ctrl+C | Quit |

Place the PCB face-down on any flat surface. Walk away. Arm it. Anything that moves or touches it will trigger the alarm.

## File structure
mouse-alarm/

├── alarm.py        ← entry point

├── dashboard.py    ← live terminal UI

├── config.py       ← all settings

├── sound.py        ← cross-platform beep

├── alarm_log.txt   ← auto-generated event log

└── requirements.txt
## Configuration

Edit `config.py` to tune sensitivity:

| Setting | Default | Description |
|---|---|---|
| `THRESHOLD` | `8` | Pixel distance to count as motion. Lower = more sensitive |
| `COOLDOWN` | `3.0` | Seconds between repeated alarms |
| `VERSION` | `1.0.0` | App version shown in dashboard |

## Requirements

- Python 3.8+
- pynput 1.7+
- A USB mouse (or bare mouse PCB)

## What the dashboard looks like
Mouse Alarm  v1.0.0

────────────────────────────────────

Status   [ ARMED   ]

Alerts   3

Uptime   47s

────────────────────────────────────

[click] ARM/DISARM     [Ctrl+C] quit
[09:14:22] ARMED                                #These are just examples

[09:14:31] MOTION — 12.4px

[09:14:35] MOTION — 9.1px