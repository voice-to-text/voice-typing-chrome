# Contributing to voice-typing-chrome

Pull requests and issue reports that add missing entries or fix outdated details are welcome.

1. Keep `data/*.csv` column headers intact.
2. Keep `tools/` scripts standard-library Python 3.9+ only.
3. Verify locally before opening a PR:

```bash
python3 tools/dictation_roi.py --words-per-day 2500 --typing-wpm 45 --voice-wpm 130
```