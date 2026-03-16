"""
Music player logic using pygame.mixer for audio playback.
"""

import random
import sys
import time
from pathlib import Path
from typing import List

try:
    import pygame
    pygame.mixer.init()
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False


class MusicPlayer:
    def __init__(self, files: List[Path], shuffle: bool = False, volume: float = 0.8):
        if not PYGAME_AVAILABLE:
            raise RuntimeError("pygame not installed. Run: pip install pygame")
        self.playlist = files[:]
        if shuffle:
            random.shuffle(self.playlist)
        self.volume = max(0.0, min(1.0, volume))
        self.current_idx = 0
        pygame.mixer.music.set_volume(self.volume)

    def _display_status(self, path: Path, idx: int, total: int):
        print(f"\n  🎵 [{idx+1}/{total}] {path.name}")
        print(f"     Volume: {int(self.volume * 100)}%")
        print("  Controls: [n]ext  [p]rev  [+/-] volume  [q]uit  [Enter] pause/resume")

    def _play(self, path: Path):
        pygame.mixer.music.load(str(path))
        pygame.mixer.music.play()

    def run(self):
        import threading

        print("\n🎶 Terminal Music Player")
        print(f"   {len(self.playlist)} tracks loaded\n")

        paused = False
        running = True

        def input_loop():
            nonlocal paused, running
            while running:
                try:
                    cmd = input().strip().lower()
                except EOFError:
                    break
                if cmd == "q":
                    running = False
                    pygame.mixer.music.stop()
                elif cmd == "n":
                    self.current_idx = (self.current_idx + 1) % len(self.playlist)
                    self._play(self.playlist[self.current_idx])
                    self._display_status(self.playlist[self.current_idx], self.current_idx, len(self.playlist))
                elif cmd == "p":
                    self.current_idx = (self.current_idx - 1) % len(self.playlist)
                    self._play(self.playlist[self.current_idx])
                    self._display_status(self.playlist[self.current_idx], self.current_idx, len(self.playlist))
                elif cmd == "+":
                    self.volume = min(1.0, self.volume + 0.1)
                    pygame.mixer.music.set_volume(self.volume)
                    print(f"  Volume: {int(self.volume * 100)}%")
                elif cmd == "-":
                    self.volume = max(0.0, self.volume - 0.1)
                    pygame.mixer.music.set_volume(self.volume)
                    print(f"  Volume: {int(self.volume * 100)}%")
                elif cmd == "" or cmd == " ":
                    if paused:
                        pygame.mixer.music.unpause()
                        paused = False
                        print("  ▶ Resumed")
                    else:
                        pygame.mixer.music.pause()
                        paused = True
                        print("  ⏸ Paused")

        t = threading.Thread(target=input_loop, daemon=True)
        t.start()

        # Playback loop
        self._play(self.playlist[self.current_idx])
        self._display_status(self.playlist[self.current_idx], self.current_idx, len(self.playlist))

        while running:
            time.sleep(0.5)
            if not pygame.mixer.music.get_busy() and not paused and running:
                self.current_idx = (self.current_idx + 1) % len(self.playlist)
                if self.current_idx == 0:
                    print("\n  ✅ Playlist complete. Restarting...")
                self._play(self.playlist[self.current_idx])
                self._display_status(self.playlist[self.current_idx], self.current_idx, len(self.playlist))

        print("\n  👋 Goodbye!")
        pygame.mixer.quit()
