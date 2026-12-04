import board
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15

#Creates the ads object to connect it w9it the I2C
ads = ADS1115(board.I2C())

# Sets up the analog input and reads the slider voltage
slider = AnalogIn(ads, ads1x15.Pin.A0)   # change if your slider is on another channel

# Defines Brightness
def brightness():
    # Reads the sliders voltage and divides it by 3.3 to get a scale of 0.0 to 1.0
    # Min and max ensures that the results stays with in 0.0 to 1.0
    return max(0.0, min(1.0, slider.voltage / 3.3))
