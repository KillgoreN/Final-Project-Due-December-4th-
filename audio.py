from time import sleep
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone

# Passive piezo buzzer on BCM GPIO 18 (physical pin 12)
buzzer = TonalBuzzer(18)

# ---------------- Songs ----------------
# (note_name_or_None, duration_in_beats)
JINGLE_BELLS = [
    ("E4", 1.0), ("E4", 1.0), ("E4", 2.0),
    ("E4", 1.0), ("E4", 1.0), ("E4", 2.0),
    ("E4", 1.0), ("G4", 1.0), ("C4", 1.5), ("D4", 0.5),
    ("E4", 4.0),

    ("F4", 1.0), ("F4", 1.0), ("F4", 1.5), ("F4", 0.5),
    ("F4", 1.0), ("E4", 1.0), ("E4", 1.0), ("E4", 0.5), ("E4", 0.5),
    ("E4", 1.0), ("D4", 1.0), ("D4", 1.0), ("E4", 1.0),
    ("D4", 2.0), ("G4", 2.0),

    ("E4", 1.0), ("E4", 1.0), ("E4", 2.0),
    ("E4", 1.0), ("E4", 1.0), ("E4", 2.0),
    ("E4", 1.0), ("G4", 1.0), ("C4", 1.5), ("D4", 0.5),
    ("E4", 4.0),

    ("F4", 1.0), ("F4", 1.0), ("F4", 1.5), ("F4", 0.5),
    ("F4", 1.0), ("E4", 1.0), ("E4", 1.0), ("E4", 0.5), ("E4", 0.5),
    ("G4", 1.0), ("G4", 1.0), ("F4", 1.0), ("D4", 1.0),
    ("C4", 4.0),
]

JINGLE_BELL_ROCK = [
    # --- Verse 1 ---
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 0.5), ("A4", 0.5), ("D5", 1.5),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("G4", 1.5),
    (None, 0.5),

    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 1.5),
    (None, 0.5),

    ("A4", 0.5), ("A4", 0.5), ("B4", 0.5), ("B4", 0.5),
    ("A4", 1.0), ("F#4", 1.0), ("D5", 1.0),
    (None, 1.0),

    # --- Verse 2 ---
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 0.5), ("A4", 0.5), ("D5", 1.5),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("G4", 1.5),
    (None, 0.5),

    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 1.5),
    (None, 0.5),

    ("A4", 0.5), ("A4", 0.5), ("B4", 0.5), ("B4", 0.5),
    ("A4", 1.0), ("F#4", 1.0), ("D5", 1.0),
    (None, 1.0),

    # --- Bridge ---
    ("F#5", 1.0), ("E5", 0.5), ("D5", 0.5),
    ("B4", 1.0), ("D5", 1.0),
    ("A4", 1.0), ("B4", 0.5), ("A4", 0.5),
    ("F#4", 2.0),

    ("G4", 0.5), ("A4", 0.5), ("B4", 0.5), ("C#5", 0.5),
    ("D5", 1.0), ("B4", 1.0),
    ("A4", 2.0),
    (None, 0.5),

    ("F#5", 1.0), ("E5", 0.5), ("D5", 0.5),
    ("B4", 1.0), ("D5", 1.0),
    ("E5", 1.0), ("D5", 0.5), ("B4", 0.5),
    ("C#5", 2.0),

    ("D5", 0.5), ("E5", 0.5), ("F#5", 0.5), ("E5", 0.5),
    ("D5", 0.5), ("C#5", 0.5), ("B4", 0.5), ("A4", 0.5),
    ("A4", 1.0), ("A4", 1.0),
    (None, 1.0),

    # --- Outro hook ---
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("A4", 0.5), ("B4", 0.5), ("A4", 0.5), ("F#4", 0.5),
    ("D5", 2.0),
]

# key number -> (seconds per beat, melody). Add more songs here.
SONGS = {
    1: (0.4, JINGLE_BELLS),
    2: (0.5, JINGLE_BELL_ROCK),
}

# ---------------- Playback ----------------
# Whatever code picks the song just calls set_song(1), set_song(2), ...
# set_song(0) (or any number not in SONGS) silences the buzzer.
current_song = 1


def set_song(key):
    global current_song
    current_song = key


def play_song(key):
    """Play song `key` once. Returns False early if set_song() changed it mid-song."""
    beat, melody = SONGS[key]
    for note, beats in melody:
        if current_song != key:
            buzzer.stop()
            return False
        duration = beats * beat
        if note is None:
            buzzer.stop()
            sleep(duration)
        else:
            buzzer.play(Tone(note))
            note_on = duration * 0.85
            sleep(note_on)
            buzzer.stop()
            sleep(duration - note_on)
    return True


def run():
    """Loop forever, replaying whichever song is currently selected."""
    try:
        while True:
            key = current_song
            if key in SONGS:
                if play_song(key):
                    sleep(0.5)
            else:
                buzzer.stop()
                sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        buzzer.stop()
        buzzer.close()


if __name__ == "__main__":
    run()
