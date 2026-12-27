# CLI reference, dataset schemas, and workflows

Technical documentation for `voice-typing-chrome` (`tools/dictation_roi.py` and `data/`).

## Running `dictation_roi.py`

```bash
python3 tools/dictation_roi.py --words-per-day 2500 --typing-wpm 45 --voice-wpm 130
```

Options:
- `--words-per-day`: Words written per workday
- `--typing-wpm`: Your typing speed in WPM
- `--voice-wpm`: Your dictation speed in WPM
- `--workdays`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_voice_typing_apps.csv` (45 rows): `app_name, category, workflow_benefit`
- `data/02_dictation_professions.csv` (35 rows): `profession, sector, key_benefit`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Dictation AI: Voice Typing](https://chromewebstore.google.com/detail/edcdiopgodhpogimhkpaoliohjcehjnj?utm_source=github&utm_medium=docs&utm_campaign=voice-typing-chrome) from the Chrome Web Store.