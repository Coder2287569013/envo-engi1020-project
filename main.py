#Note: we could continue using pygame for processing inputs, or switch to "keyboard" lib. - Vlad
import sys
import pygame
from threading import Thread, Lock
from MotorControl import MotorSystem, IN1, IN2, IN3, IN4
from ThresholdControl import ThresholdControl
from SensorRead import SensorRead
from PySide6.QtWidgets import QApplication
from GraphGUI import GraphGUI

pygame.init()

arduino_lock = Lock()

cell_size = 128
width = 5
height = 5
font = pygame.font.SysFont("Arial", 56)

motor_sys = MotorSystem(IN1, IN2, IN3, IN4, arduino_lock)

def gui():
    sensor_read = SensorRead(arduino_lock)
    threshold_control = ThresholdControl(arduino_lock)
    threshold_control.run()
    app = QApplication(sys.argv)
    main = GraphGUI(threshold_control, sensor_read, arduino_lock)
    main.show()
    app.exec()

class MoveCell():
    def __init__(self,x,y,w,h,color,text):
        self.rect = pygame.Rect(x,y,w,h)
        self.color = color
        self.text = font.render(text, True, (255,255,255))
        self.text_rect = self.text.get_rect(center=self.rect.center)
        
    def display(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        screen.blit(self.text, self.text_rect)

screen = pygame.display.set_mode((width*cell_size, height*cell_size))
pygame.display.set_caption("Movement")
clock = pygame.time.Clock()

forward_cell = MoveCell(2*cell_size, cell_size, cell_size, cell_size, (255,0,0), "W")
backward_cell = MoveCell(2*cell_size, 3*cell_size, cell_size, cell_size, (255,0,0), "S")
left_cell = MoveCell(cell_size, 2*cell_size, cell_size, cell_size, (255,0,0), "A")
right_cell = MoveCell(3*cell_size, 2*cell_size, cell_size, cell_size, (255,0,0), "D")

graphing_thread = Thread(target=gui)
graphing_thread.start()

while True:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            break
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                forward_cell.color = (0,255,0)
                motor_sys.forward()
            elif event.key == pygame.K_s:
                backward_cell.color = (0,255,0)
                motor_sys.backward()
            elif event.key == pygame.K_a:
                left_cell.color = (0,255,0)
                motor_sys.left()
            elif event.key == pygame.K_d:
                right_cell.color = (0,255,0)
                motor_sys.right()
            motor_sys.move()
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                forward_cell.color = (255,0,0)
            elif event.key == pygame.K_s:
                backward_cell.color = (255,0,0)
            elif event.key == pygame.K_a:
                left_cell.color = (255,0,0)
            elif event.key == pygame.K_d:
                right_cell.color = (255,0,0)
            motor_sys.stop()
            motor_sys.move()

    forward_cell.display(screen)
    backward_cell.display(screen)
    left_cell.display(screen)
    right_cell.display(screen)
    pygame.display.update()

    clock.tick(120)