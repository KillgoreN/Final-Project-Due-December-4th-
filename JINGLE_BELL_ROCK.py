import signal
import sys
import keypad
from keypad import sleep
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone
import keypad

# Use BCM GPIO 18 (physical pin 12) with a passive piezo buzzer
buzzer = TonalBuzzer(26)

# Tempo: ~120 BPM (0.5s per quarter note)
BEAT = 0.5
REPEAT = 1

# (note_name_or_None, duration_in_beats)
MELODY = [
    # --- Verse 1 ---
    # "Jingle bell, jingle bell, jingle bell rock"
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    # "Jingle bells swing and jingle bells ring"
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 0.5), ("A4", 0.5), ("D5", 1.5),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("G4", 1.5),
    (None, 0.5),

    # "Snowin' and blowin' up bushels of fun"
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 1.5),
    (None, 0.5),

    # "Now the jingle hop has begun"
    ("A4", 0.5), ("A4", 0.5), ("B4", 0.5), ("B4", 0.5),
    ("A4", 1.0), ("F#4", 1.0), ("D5", 1.0),
    (None, 1.0),

    # --- Verse 2 ---
    # "Jingle bell, jingle bell, jingle bell rock"
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    # "Jingle bells chime in jingle bell keypad"
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 0.5), ("A4", 0.5), ("D5", 1.5),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("G4", 1.5),
    (None, 0.5),

    # "Dancin' and prancin' in Jingle Bell Square"
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 1.5),
    (None, 0.5),

    # "In the frosty air"
    ("A4", 0.5), ("A4", 0.5), ("B4", 0.5), ("B4", 0.5),
    ("A4", 1.0), ("F#4", 1.0), ("D5", 1.0),
    (None, 1.0),

    # --- Bridge ---
    # "What a bright keypad, it's the right keypad"
    ("F#5", 1.0), ("E5", 0.5), ("D5", 0.5),
    ("B4", 1.0), ("D5", 1.0),
    ("A4", 1.0), ("B4", 0.5), ("A4", 0.5),
    ("F#4", 2.0),

    # "To rock the night away"
    ("G4", 0.5), ("A4", 0.5), ("B4", 0.5), ("C#5", 0.5),
    ("D5", 1.0), ("B4", 1.0),
    ("A4", 2.0),
    (None, 0.5),

    # "Jingle bell keypad is a swell keypad"
    ("F#5", 1.0), ("E5", 0.5), ("D5", 0.5),
    ("B4", 1.0), ("D5", 1.0),
    ("E5", 1.0), ("D5", 0.5), ("B4", 0.5),
    ("C#5", 2.0),

    # "To go glidin' in a one-horse sleigh"
    ("D5", 0.5), ("E5", 0.5), ("F#5", 0.5), ("E5", 0.5),
    ("D5", 0.5), ("C#5", 0.5), ("B4", 0.5), ("A4", 0.5),
    ("A4", 1.0), ("A4", 1.0),
    (None, 1.0),

    # --- Outro Hook ---
    # "Giddy-up jingle horse, pick up your feet / Jingle around the clock"
    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),

    # "Mix and a-mingle in the jingling feet / That's the jingle bell rock!"
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("A4", 0.5), ("B4", 0.5), ("A4", 0.5), ("F#4", 0.5),
    ("D5", 2.0),
]


def JBR_RUN(): 
    try:
        while True:
            for note, beats in MELODY:
                if note:
                    buzzer.play(Tone(note))
                keypad.sleep(beats * BEAT * 0.85)
                buzzer.stop()
                keypad.sleep(beats * BEAT * 0.15)
    finally:
        buzzer.stop()
        buzzer.close()


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))  
    JBR_RUN()


if __name__ == "__main__":
    play_song()

