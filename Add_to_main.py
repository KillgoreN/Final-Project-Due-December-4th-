Mode = {
    "1": ws2812Theo.run,
    "2": ws2812Nick.run,
}

Song = {
    "1": jingleBells,
    "2": jingleBellRock,
}

song_proc = None


def stop_song():
    global song_proc
    if song_proc is not None:
        song_proc.terminate()
        song_proc.wait()            # make sure the buzzer pin is free
        song_proc = None


def start_song(key):
    """Run the song file for this key (silence if the key has none)."""
    global song_proc
    stop_song()
    song = Song.get(key)
    if song is not None:
        song_proc = subprocess.Popen([sys.executable, song.__file__])
