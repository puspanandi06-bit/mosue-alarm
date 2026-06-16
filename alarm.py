import math, time
from pynput import mouse
from sound     import beep
from config    import THRESHOLD, COOLDOWN
from dashboard import Dashboard

dash = Dashboard()

state = {
    "armed":      False,
    "last_alarm": 0,
    "prev_x":     None,
    "prev_y":     None,
}

def on_move(x, y):
    if not state["armed"]: return
    if state["prev_x"] is None:
        state["prev_x"], state["prev_y"] = x, y; return

    dist = math.hypot(x - state["prev_x"], y - state["prev_y"])
    state["prev_x"], state["prev_y"] = x, y
    now = time.time()

    if dist > THRESHOLD and (now - state["last_alarm"]) > COOLDOWN:
        dash.alerts += 1
        dash.log(f"MOTION — {dist:.1f}px")
        beep()
        state["last_alarm"] = now

def on_click(x, y, button, pressed):
    if not pressed: return
    state["armed"] = not state["armed"]
    state["prev_x"] = None
    dash.armed = state["armed"]
    dash.log("ARMED" if state["armed"] else "DISARMED")

dash.render()  # draw dashboard on startup
with mouse.Listener(on_move=on_move, on_click=on_click) as l:
    l.join()