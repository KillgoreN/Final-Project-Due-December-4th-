from rpi5_ws2812.ws2812 import Color, WS2812SpiDriver
from slider import brightness
import time

if __name__ == "__main__":
    try:
        loop = 0
        strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count=27).get_strip()
        while loop < 5:
            for i in range(0, 27, 2):
                b = brightness()
                strip.set_pixel_color(i, Color(int(255 * b), 0, 0))
                strip.show()
                time.sleep(0.1)
                print(i)

            for i in range(1, 26, 2):
                b = brightness()
                strip.set_pixel_color(i, Color(0, int(99 * b), 0))
                strip.show()
                time.sleep(.1)

            time.sleep(2)
            strip.clear()

            for i in range(26, -1, -2):
                b = brightness()
                strip.set_pixel_color(i, Color(0, int(99 * b), 0))
                strip.show()
                time.sleep(0.1)
                print(i)

            for i in range(25, 0, -2):
                b = brightness()
                strip.set_pixel_color(i, Color(int(99 * b), 0, 0))
                strip.show()
                time.sleep(.1)

            time.sleep(2)
            loop += 1
    finally:
        strip.clear()
