"""
Terminal Music Player
A CLI music player that plays local audio files using pygame.
"""

import argparse
from pathlib import Path
from src.player import MusicPlayer


def parse_args():
    parser = argparse.ArgumentParser(description="Terminal Music Player")
    parser.add_argument("path", nargs="?", default=".", help="Music file or directory")
    parser.add_argument("--shuffle", action="store_true", help="Shuffle playlist")
    parser.add_argument("--volume", type=float, default=0.8, help="Volume 0.0-1.0 (default: 0.8)")
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.path)

    # Collect audio files
    supported = {".mp3", ".wav", ".ogg", ".flac"}
    if input_path.is_file():
        files = [input_path] if input_path.suffix.lower() in supported else []
    else:
        files = [f for f in sorted(input_path.rglob("*")) if f.suffix.lower() in supported]

    if not files:
        print(f"❌ No supported audio files found in '{input_path}'")
        print(f"   Supported: {', '.join(supported)}")
        return

    player = MusicPlayer(files, shuffle=args.shuffle, volume=args.volume)
    player.run()


if __name__ == "__main__":
    main()
