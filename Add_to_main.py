from time import sleep
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone

buzzer = TonalBuzzer(18)


SONGS = {
    1: (0.4, JINGLE_BELLS.run),
    2: (0.5, JINGLE_BELL_ROCK.run),
}

current_song = 0   # 0 = silent until set_song() is called


def set_song(key):
    global current_song
    current_song = key


def run():
    while True:
        song = current_song
        if song not in SONGS:
            sleep(0.05)
            continue
        beat, melody = SONGS[song]
        for note, beats in melody:
            if current_song != song:      # new song picked: stop this one
                break
            if note:
                buzzer.play(Tone(note))
            sleep(beats * beat * 0.85)
            buzzer.stop()
            sleep(beats * beat * 0.15)
