from engi1020.arduino.api import *

class SensorRead():
    def __init__(self, lock):
        self.lock = lock
    def read_values(self):
        with self.lock:
            value_dict = {
                "temperature": temp_humid_get_temp(),
                "humidity": temp_humid_get_humidity(),
                "light": analog_read(6),
                "distance": ultra_get_centimeters(2)
            }
            return value_dict