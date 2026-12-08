from engi1020.arduino.api import *

IN1 = 8
IN2 = 9
IN3 = 10
IN4 = 11

class MotorSystem():
    def __init__(self, in1, in2, in3, in4, lock):
        self.m = (in1, in2, in3, in4)
        self.pin_vals = ()
        self.lock = lock

    def move(self):
        with self.lock:
            for i in range(len(self.pin_vals)):
                digital_write(self.m[i], self.pin_vals[i])

    def forward(self):
        self.pin_vals = (0,1,0,1)

    def backward(self):
        self.pin_vals = (1,0,1,0)

    def stop(self):
        self.pin_vals = (0,0,0,0)

    def right(self):
        self.pin_vals = (0,1,1,0)

    def left(self):
        self.pin_vals = (1,0,0,1)
