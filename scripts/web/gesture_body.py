"""What scripts/web/gesture.sh does: one gesture in the mobile browser.

gesture.sh runs under bash AND under python3 (a model that writes the interpreter of
the neighbouring command gets the same tool, not a permission denial). The logic
lives here, so neither file has to pretend to be the other language.
"""
import os
import subprocess
import sys
import time

GESTURES = ("tap", "long-press", "swipe", "scroll", "choose", "back", "enter", "reload", "url")

ARGS = sys.argv[1:]
GESTURE = ARGS[0] if ARGS else ""
if GESTURE not in GESTURES:
    print(f"unknown gesture: {GESTURE}")
    sys.exit(2)

BROWSER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browser.py")
CODE = subprocess.run([sys.executable, BROWSER, *ARGS]).returncode
if CODE:
    # the browser refused: its code is the answer (the shell version exited with it too)
    sys.exit(CODE)
time.sleep(1)
print("done:", *ARGS)
