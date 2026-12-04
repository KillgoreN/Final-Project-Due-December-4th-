from rpi5_ws2812.ws2812 import Color, WS2812SpiDriver #Library controling the LEDs 
from slider import brightness
import keypad


def run():
    strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count=27).get_strip()
     # Initialize the WS2812 strip with int(255 * b) leds and SPI channel 0, CE0
    try:
        loop = 0
        while loop < 5:
            #LEDS ligt up linearly one by one 
            for i in range(27):
                b = brightness()
                strip.set_pixel_color(i, Color(int(255 * b), 0, 0)) # Color of the light & and lights up each led one by one
                strip.show() # Set LEDs to output 
                keypad.sleep(0.1)
                print(i)

            # reverse traversal
            for i in range(26, -1, -1):
                b = brightness()
                strip.set_pixel_color(i, Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.1)

            loop += 1
    finally:
        strip.clear()

# creates a run function to be abel to be used in __main__ 
if __name__ == "__main__":
    run()
