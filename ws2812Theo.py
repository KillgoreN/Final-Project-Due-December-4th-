from rpi5_ws2812.ws2812 import Color, WS2812SpiDriver
from slider import brightness
import keypad

def run():
    strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count=27).get_strip()
    # Initialize the WS2812 strip with int(255 * b) leds and SPI channel 0, CE0
    try:
        loop = 0
        strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count=27).get_strip() #Alternating Red lights
        while loop < 5:
            for i in range(0, 27, 2):
                b = brightness()
                strip.set_pixel_color(i, Color(int(255 * b), 0, 0))
                strip.show()
                keypad.sleep(0.1)
                print(i)

            for i in range(1, 26, 2): # Alternating Green Lights
                b = brightness()
                strip.set_pixel_color(i, Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(.1)

            keypad.sleep(2)
            strip.clear()
            # Strips light up in reverse order
            for i in range(26, -1, -2): #Alternating Green lights
                b = brightness()
                strip.set_pixel_color(i, Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.1)
                print(i)

            for i in range(25, 0, -2): # Alternating Red Lights
                b = brightness()
                strip.set_pixel_color(i, Color(int(255 * b), 0, 0))
                strip.show()
                keypad.sleep(.1)

            keypad.sleep(2)
            loop += 1
    finally:
        strip.clear()

    if __name__ == "__main__":
        run()
