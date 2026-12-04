import signal
import sys
import keypad # Import so it can work with the keypad 
from keypad import sleep 
from gpiozero import TonalBuzzer  # Allows it to play different pitches 
from gpiozero.tones import Tone # Coverts notes into frequencies 


buzzer = TonalBuzzer(26) # buzzer output to pin 26 

BEAT = 0.5 # Controls beats per minute 0.5 = 120 bpm 

# Used AI to write the song as Notes and beat length  
MELODY = [
   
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

    ("D5", 0.5), ("D5", 0.5), ("D5", 1.0),
    ("C#5", 0.5), ("C#5", 0.5), ("C#5", 1.0),
    ("B4", 0.5), ("C#5", 0.5), ("B4", 0.5), ("F#4", 1.5),
    (None, 0.5),
    
    ("E4", 0.5), ("F#4", 0.5), ("G4", 0.5), ("A4", 0.5),
    ("B4", 1.0), ("A4", 1.0),
    ("A4", 0.5), ("B4", 0.5), ("A4", 0.5), ("F#4", 0.5),
    ("D5", 2.0),
]


def JBR_RUN(): 
    try:
        while True: # Song loops forever
            for note, beats in MELODY: # Reads both the note and beats within MELODY
                if note: 
                    buzzer.play(Tone(note)) # Plays the note
                keypad.sleep(beats * BEAT * 0.85) # Holds the note for 85% of its duratioln 
                buzzer.stop() # Quites the buzzer
                keypad.sleep(beats * BEAT * 0.15) # Sleeps its for the other 15% preventing merging notes
    finally: # Stops the code
        buzzer.stop()
        buzzer.close()


if __name__ == "__main__": # Allows the file to be imported and ran in main
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))  #SIGTERM stops the code but doesnt raise KeyboardInterupt Lambda and sys.exit cleansup the code from whatever position it was ended at. 
    JBR_RUN() #function to be calledd to run within main
