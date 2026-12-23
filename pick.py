#!/usr/bin/env python3
"""Pick a type of game by skill, time and format.

    python pick.py --skill memory --minutes 5
    python pick.py --format cards
    python pick.py --age children --minutes 10

Standard library only. The data is in games.csv.
"""
import argparse
import csv
import pathlib

ROWS = list(csv.DictReader(pathlib.Path(__file__).with_name("games.csv").open(encoding="utf-8", newline="")))


def select(rows, skill="", minutes=None, fmt="", age=""):
    def ok(r):
        return (skill.lower() in r["main_skill_loaded"].lower()
                and fmt.lower() in r["format"].lower()
                and (minutes is None or float(r["min_minutes"]) <= minutes)
                and (not age or age.lower() in r["age"].lower() or r["age"] == "All ages"))
    return [r for r in rows if ok(r)]


def main():
    p = argparse.ArgumentParser(description="Pick a type of game by skill, time and format.")
    p.add_argument("--skill", default="", help="memory, inhibition, planning, attention, visual...")
    p.add_argument("--minutes", type=float, help="time you have")
    p.add_argument("--format", default="", help="phone, cards, board, paper, browser...")
    p.add_argument("--age", default="", help="children or adults")
    a = p.parse_args()
    found = select(ROWS, a.skill, a.minutes, a.format, a.age)
    for r in found:
        print(f"{r['game_type']}\n  Loads: {r['main_skill_loaded']}\n  {r['typical_session']} | {r['format']} | {r['age']}")
    print(f"{len(found)} match(es)." if found else "No match. Try fewer filters.")


if __name__ == "__main__":
    main()
