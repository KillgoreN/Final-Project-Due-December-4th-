from time import sleep
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone

buzzer = TonalBuzzer(18)


SONGS = {
    1: (0.4, JINGLE_BELLS.run),
    2: (0.5, JINGLE_BELL_ROCK.run),
}

current_song = 0  

def set_song(key):
    global current_song
    current_song = key


def play_song(key):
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


def Piezo():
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
    Piezo()
