# Interactive Christmas Tree Display

A Raspberry Pi 5 drives a laser-cut green acrylic Christmas tree (15 in tall) framed with a WS2812 RGB LED strip. A 4-button membrane keypad picks one of four modes: three LED lighting modes and a fourth that plays *Jingle Bell Rock* on three piezo speakers. A slide potentiometer, read through an ADS1115 converter, sets the LED brightness.

## 1. Build and wiring

[Wiring diagram] <img width="1320" height="720" alt="wiring" src="https://github.com/user-attachments/assets/435e4c24-dad3-4213-acf7-9a2f5d737b11" />


### Parts

| Part | Notes |
|---|---|
| Raspberry Pi 5 | Raspberry Pi OS |
| 2 conjoined breadboards | hold the ADS1115, slide pot, keypad and piezos |
| ADS1115 16-bit ADC | reads the slide pot over I²C |
| Slide potentiometer | brightness control |
| 4-button membrane keypad | mode select |
| 3 piezo speakers | wired straight to GPIO 26 |
| WS2812 RGB strip (27 LEDs) | cut and soldered into segments that frame the tree |
| 15 in green laser-cut acrylic tree | strip is attached to it |

### Connections

| From | To | Notes |
|---|---|---|
| Slide pot outer legs | 3.3 V and GND | the code divides by 3.3 V |
| Slide pot wiper | ADS1115 **A0** | |
| ADS1115 VDD / GND | Pi 3V3 / GND | |
| ADS1115 SDA / SCL | Pi GPIO2 / GPIO3 | I²C bus 1 |
| Keypad row pin | Pi GPIO 21 | |
| Keypad column pins | Pi GPIO 23, 12, 16, 20 | read as keys 3, 4, 1, 2 |
| Strip DIN | Pi SPI0 MOSI (GPIO10, pin 19) | the strip is driven over SPI |
| Strip 5V and GND | Pi 5V and GND | share ground with everything else |
| Piezos 1, 2, 3 (signal lead) | Pi GPIO 26 | other lead to GND |

**Strip joints:** the strip was cut into segments and soldered back together so it outlines the tree. Keep the data direction (DIN to DOUT) the same on every segment. The strip has 27 LEDs in total.

## 2. Code installation and example

### Install

1. Enable the buses: `sudo raspi-config` → *Interface Options* → enable **I2C** and **SPI**, then reboot.
2. Get the code:

   ```bash
   git clone https://github.com/KillgoreN/Final-Project-Due-December-4th-.git
   cd Final-Project-Due-December-4th-
   ```

3. Install the libraries:

   ```bash
   sudo apt install python3-pip python3-gpiozero python3-lgpio
   pip install adafruit-blinka adafruit-circuitpython-ads1x15 rpi5-ws2812
   ```

4. Run it:

   ```bash
   python3 __main__.py
   ```

### Using it

| Key | Action |
|---|---|
| 1 | lighting mode 1 (`ws2812Theo.py`) |
| 2 | lighting mode 2 (`ws2812Nick.py`) |
| 3 | lighting mode 3 (`ws2812EJ.py`) |
| 4 | toggle: first press plays *Jingle Bell Rock* (`JINGLE_BELL_ROCK.py`) on the piezos, second press turns the music off |

Move the slide pot at any time to change brightness. Pressing another key stops the current lighting mode and starts the new one.

### Example: reading the slider on its own

`slider.py` turns the ADS1115 reading on channel A0 into a brightness between 0.0 and 1.0:

```python
from slider import brightness

print(brightness())   # 0.0 at one end of the slider, 1.0 at the other
```

Each lighting mode calls `brightness()` every frame and scales its colours by the result.

## 3. Program flow chart

[Program flow chart] <img width="1320" height="1240" alt="flowchart" src="https://github.com/user-attachments/assets/cb23697b-7142-4fdc-92c1-5cb8bc5548c8" />


### What each step does

1. **Start.** `python3 __main__.py` begins execution.
2. **Initialise hardware.** The program opens the SPI connection to the WS2812 strip, sets up the ADS1115 on I²C (`slider.py`), and sets up the keypad GPIO pins (`keypad.py`).
3. **Wait for a key.** `keypad.wait_for_key()` blocks until one of the four buttons is pressed.
4. **Choose a mode.** A dictionary maps each key to a mode function, so the program runs the matching mode without a chain of `if` statements.
5. **Lighting modes (keys 1–3).** The mode loops: read `slider.brightness()`, compute the colour of every LED for this frame, scale by brightness, and send the frame to the strip's 27 LEDs.
6. **Song toggle (key 4).** The first press starts *Jingle Bell Rock*: the program steps through the note list and drives the piezo speakers on GPIO 26. The second press acts as an off button and stops the music.
7. **Return and repeat.** A new keypress ends a running lighting mode, and a second press of key 4 ends the music (dashed arrows). Either way the program returns to step 3, so you can switch modes at any time.

## 4. Repository files

| File | Purpose |
|---|---|
| `__main__.py` | entry point: setup, key-to-mode dictionary, main loop |
| `keypad.py` | reads the membrane keypad and signals key presses |
| `slider.py` | ADS1115 reading of the slide pot, returned as brightness 0.0–1.0 |
| `ws2812Theo.py`, `ws2812Nick.py`, `ws2812EJ.py` | the three LED lighting modes |
| `JINGLE_BELL_ROCK.py` | the song played on the piezo speakers |

## 5. References

Gina, Maddie, Maria, all helped in various stages such as soldering, configuring the RGB strip and downloading the right libraries. They essentially helped us when we were stuck in the beginning of the project and helped us get going. 

We used Claude to help format this READ.ME document. We also used many articles and other github repositories throughout our project. We used Claude when trying to get the keypad inputs to start the different modes as we were struggling with that part.

Sources: 
Buzzer reference: https://docs.sunfounder.com/projects/davinci-kit/en/latest/python_pi5/pi5_1.2.2_passive_buzzer_python.html

ws2812b RGB strip reference: https://core-electronics.com.au/guides/fully-addressable-rgb-raspberry-pi/

Slide Potentiometer references: https://newbiely.com/tutorials/raspberry-pi/raspberry-pi-potentiometer-led

Keypad References: https://www.donskytech.com/setup-keypad-with-raspberry-pi/
