from rpi5_ws2812.ws2812 import Color, WS2812SpiDriver
import time

if __name__ == "__main__":

    # Initialize the WS2812 strip with 100 leds and SPI channel 0, CE0
    try:
        i = 0
        j = 0
        loop = 0
        strip = WS2812SpiDriver(spi_bus=0, spi_device=0, led_count= 27).get_strip()
        while loop < 10:
            # Color Assignments for each row
            # 1st Row
            for i in range(0, 7, 2):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                time.sleep(0.4)
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                time.sleep(0.4)
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                time.sleep(0.4)
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                time.sleep(0.4)
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                time.sleep(0.4)
                print(i)
                
            # Blink Pattern after filling up
            strip.clear()
            time.sleep(0.5)
            
            for i in range(0, 7, 2):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            time.sleep(1)    
            strip.clear()
            time.sleep(0.5)
            
            
            for i in range(0, 7, 2):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            for i in range(1, 6, 2):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
            for i in range(3, 4, 17):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
        
            
            # 2nd Row    
            for i in range(7, 28, 19):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 3rd Row
            for i in range(8, 27, 17):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 4th Row
            for i in range(9, 26, 15):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
            # 5th Row    
            for i in range(10, 25, 13):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 6th Row
            for i in range(11, 24, 11):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 7th Row
            for i in range(12, 23, 9):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
                
            # 8th Row    
            for i in range(13, 22, 7):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
                
            # 9th Row
            for i in range(14, 21, 5):
                strip.set_pixel_color(i,Color(100, 0, 0))
                strip.show()
                print(i)
            
            # 10th Row
            for i in range(15, 20, 3):
                strip.set_pixel_color(i,Color(100, 100, 100))
                strip.show()
                print(i)
            
            # 11th Row    
            for i in range(16, 18, 1):
                strip.set_pixel_color(i,Color(0, 100, 0))
                strip.show()
                print(i)
            
            
            loop += 5

       
       
           

        
            # Hold Pattern    
            time.sleep(100)
            loop +=1
            
            
            
    finally:
        strip.clear()
