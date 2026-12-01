from engi1020.arduino.api import *
from time import sleep

class ThresholdControl():
    def __init__(self, lock):
        self.ultrasonic_threshold = 0
        self.lock = lock

    def run(self):
        with self.lock:
            while True:
                try:
                    potentiometer_value = analog_read(0)
                    threshold = int(potentiometer_value * (100/1023))
                    oled_clear()
                    oled_print(f"Ultrasonic threshold: {threshold}cm")

                    if digital_read(6) == True:
                        oled_clear()
                        self.ultrasonic_threshold = threshold
                        oled_print(f"Threshold set to: {self.ultrasonic_threshold}cm")
                        sleep(2)
                        break

                    sleep(0.1)
                except KeyboardInterrupt:
                    break
