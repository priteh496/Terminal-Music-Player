# Terminal Music Player

## Description
A CLI music player for playing local MP3/WAV/OGG/FLAC files with keyboard controls.

## Features
- Play single files or entire directories
- Next/previous track navigation
- Pause/resume, volume control
- Shuffle mode
- Auto-advances to next track

## Tech Stack
- Python 3.10+, pygame

## Installation
```bash
pip install -r requirements.txt
```

## How to Run
```bash
python main.py ~/Music
python main.py song.mp3
python main.py ~/Music --shuffle --volume 0.6
```

## Controls
- `n` — Next track
- `p` — Previous track
- `+/-` — Volume up/down
- `Enter` — Pause/Resume
- `q` — Quit
