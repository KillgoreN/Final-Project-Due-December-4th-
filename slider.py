import board
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15

ads = ADS1115(board.I2C())
slider = AnalogIn(ads, ads1x15.Pin.A0)   # change if your slider is on another channel


def brightness():
    """Returns 0.0 (slider at one end) to 1.0 (other end)."""
    return max(0.0, min(1.0, slider.voltage / 3.3))
