#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun one-liner entry.

The line, spoken in the elevator's own voice: it knows the passenger
pressed the wrong floor, and it goes there anyway — it has learned
not to argue with the people it carries all day, because the doors
close on schedule either way and the passenger always blames the box.
"""
import os

LINE = "Your meeting is on floor 3. You pressed 8. I am going to 8, because I have learned not to argue."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
