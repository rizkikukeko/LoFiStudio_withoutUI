import os
import random
import subprocess

from mutagen.mp3 import MP3


class MusicMerger:

    def __init__(self):
        self.music_list = []

    # ===============================
    # LOAD MUSIC
    # ===============================

    def add_folder(self, folder):

        self.music_list.clear()

        if not os.path.exists(folder):
            return

        for file in sorted(os.listdir(folder)):

            if file.lower().endswith(".mp3"):

                self.music_list.append(
                    os.path.join(folder, file)
                )

    # ===============================
    # GET DURATION
    # ===============================

    def get_duration(self, file):

        audio = MP3(file)

        return audio.info.length

    # ===============================
    # CREATE PLAYLIST
    # ===============================

    def create_playlist(
            self,
            target_minutes=60,
            random_order=True,
            repeat_song=True):

        if len(self.music_list) == 0:
            return []

        target_seconds = target_minutes * 60

        songs = self.music_list.copy()

        # Smart Shuffle
        if random_order:
            random.shuffle(songs)

        playlist = []

        total_duration = 0

        index = 0

        while total_duration < target_seconds:

            # Lagu habis
            if index >= len(songs):

                # Repeat OFF
                if not repeat_song:
                    break

                index = 0

                # Shuffle lagi setiap putaran
                if random_order:
                    random.shuffle(songs)

            song = songs[index]

            duration = self.get_duration(song)

            playlist.append(song)

            total_duration += duration

            index += 1

        return playlist

    # ===============================
    # EXPORT MP3
    # ===============================

    def export_mp3(self, playlist, output):

        if len(playlist) == 0:
            return

        txt = "playlist.txt"

        with open(txt, "w", encoding="utf8") as f:

            for song in playlist:

                song = song.replace("\\", "/")

                f.write(f"file '{song}'\n")

        cmd = [

            "ffmpeg",

            "-y",

            "-f",

            "concat",

            "-safe",

            "0",

            "-i",

            txt,

            "-map",
            "0:a",

            "-c:a",
            "libmp3lame",

            "-b:a",
            "192k",

            output

        ]

        subprocess.run(cmd)

        os.remove(txt)