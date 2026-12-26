"""Draw a stickman in the terminal.

python stickman.py          print one stickman
python stickman.py --dance  animate him (Ctrl+C to stop)
"""
import sys
import time

STANDING = r"""
  O
 /|\
 / \
"""

DANCE = [
    STANDING,
    r"""
 \O/
  |
 / \
""",
    r"""
  O/
 /|
 / >
""",
    r"""
 \O
  |\
 < \
""",
]


def dance(delay=0.3):
    height = len(STANDING.strip("\n").splitlines())
    step = 0
    try:
        while True:
            for line in DANCE[step % len(DANCE)].strip("\n").splitlines():
                print(f"\033[K{line}")  # clear the old line, then draw
            sys.stdout.flush()
            time.sleep(delay)
            print(f"\033[{height}A", end="")  # back to the top of the figure
            step += 1
    except KeyboardInterrupt:
        print()  # leave the last pose on screen


if __name__ == "__main__":
    if "--dance" in sys.argv[1:]:
        dance()
    else:
        print(STANDING.strip("\n"))
