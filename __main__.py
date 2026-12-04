import RPi.GPIO as GPIO
import keypad
import ws2812Theo
import ws2812Nick
import ws2812EJ
import JINGLE_BELL_ROCK

# Mode control, mapping out what what pattern each number on the keypad corresponds to
Mode = {
    "1": ws2812Theo.run,
    "2": ws2812Nick.run,
    "3": ws2812EJ.run,
    "4": JINGLE_BELL_ROCK.JBR_RUN,
}

# Let user know Kepypad is active
print("Press a keypad button. Press Ctrl+C to stop.")

# Activates Keypad and controls 1, 2, 3, 4 output.
try:
    key = keypad.wait_for_key()

    while True:
        print(f"Pressed: {key}")
        keypad.wait_release()
        action = Mode.get(key)

        if action is None:
            print(f"No mode assigned to key {key}")
            key = keypad.wait_for_key()
            continue

        try:
            action()                       # play the mode
            key = keypad.wait_for_key()    # finished normally, wait for next press
        except keypad.KeyPressed as e:
            key = e.key                    # interrupted, jump straight to the new mode
        except Exception as e:
            print(f"Mode {key} failed: {e}")
            key = keypad.wait_for_key()

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    GPIO.cleanup()
