from rpi5_ws2812.ws2812 import Color, WS2812SpiDriver
import keypad
from slider import brightness


def run():
    strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count=27).get_strip()
    # Initialize the WS2812 strip with int(255 * b) leds and SPI channel 0, CE0
    try:
        loop = 0
        strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count= 27).get_strip()
        while loop < 10:
            # Color Assignments for each row
            # 1st Row
            for i in range(0, 7, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                keypad.sleep(0.4)
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                keypad.sleep(0.4)
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                keypad.sleep(0.4)
                print(i)
                
            # Blink Pattern after filling up
            strip.clear()
            keypad.sleep(0.5)
            
            for i in range(0, 7, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            keypad.sleep(1)    
            strip.clear()
            keypad.sleep(0.5)
            
            
            for i in range(0, 7, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), 0, 0))
                strip.show()
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                b = brightness()
                strip.set_pixel_color(i,Color(int(255 * b), int(255 * b), int(255 * b)))
                strip.show()
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                b = brightness()
                strip.set_pixel_color(i,Color(0, int(255 * b), 0))
                strip.show()
                print(i)
            
            
            loop += 5


      
            keypad.sleep(100)
            loop +=1
            
            
            
    finally:
        strip.clear()
        
    if __name__ == "__main__":
        run()
