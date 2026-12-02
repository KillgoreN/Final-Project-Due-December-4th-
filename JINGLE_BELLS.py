import time
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone

BEAT = 0.4   # seconds per beat; raise to slow the song down

# (note_name_or_None, duration_in_beats)
MELODY = [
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


def JB_RUN():
    buzzer = TonalBuzzer(18) 
    try:
        while True:
            for note, beats in MELODY:
                if note:
                    buzzer.play(Tone(note))
                time.sleep(beats * BEAT * 0.85)
                buzzer.stop()
                time.sleep(beats * BEAT * 0.15)
    finally:
        buzzer.stop()
        buzzer.close()


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))  
    JB_RUN()
