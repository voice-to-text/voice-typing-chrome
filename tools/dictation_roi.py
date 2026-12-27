#!/usr/bin/env python3
"""Calculate time saved per week and year by switching from typing to voice dictation."""

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description="Typing vs voice dictation time-saved calculator.")
    parser.add_argument("--words-per-day", type=float, default=2000, help="Words written per workday")
    parser.add_argument("--typing-wpm", type=float, default=45, help="Your typing speed in WPM")
    parser.add_argument("--voice-wpm", type=float, default=130, help="Your dictation speed in WPM")
    parser.add_argument("--workdays", type=int, default=250, help="Workdays per year (default: 250)")
    args = parser.parse_args()

    type_min = args.words_per_day / args.typing_wpm
    voice_min = args.words_per_day / args.voice_wpm
    saved_min_day = max(0.0, type_min - voice_min)
    saved_hr_week = saved_min_day * 5 / 60
    saved_hr_year = saved_min_day * args.workdays / 60

    print(f"Daily output: {args.words_per_day:.0f} words")
    print(f"Typing ({args.typing_wpm:.0f} WPM):   {type_min:.1f} min/day")
    print(f"Dictation ({args.voice_wpm:.0f} WPM): {voice_min:.1f} min/day")
    print("-" * 40)
    print(f"Time saved/day:  {saved_min_day:.1f} min")
    print(f"Time saved/week: {saved_hr_week:.2f} hours")
    print(f"Time saved/year: {saved_hr_year:.1f} hours")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
