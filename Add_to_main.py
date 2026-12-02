from time import sleep
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone

buzzer = TonalBuzzer(18)


SONGS = {
    1: (0.4, JINGLE_BELLS.run),
    2: (0.5, JINGLE_BELL_ROCK.run),
}

def Play():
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
    Play()
