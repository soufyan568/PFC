import pygame
import serial
import time

arduino = serial.Serial('COM5', 9600)
time.sleep(2)

pygame.init()
pygame.joystick.init()

joystick = pygame.joystick.Joystick(0)
joystick.init()

print("Joystick connected")

while True:

    pygame.event.pump()

    # X axis = turning
    x = joystick.get_axis(0)

    # Y axis = vertical
    y = joystick.get_axis(1)

    # deadzones
    if abs(x) < 0.1:
        x = 0

    if abs(y) < 0.1:
        y = 0

    # turning (bidirectional)
    turnValue = int(90 + x * 90)

    # vertical ESCs (normal ESCs)
    verticalValue = int((-y + 1) * 90)

    # limits
    turnValue = max(0, min(180, turnValue))
    verticalValue = max(0, min(180, verticalValue))

    # send both values
    message = f"{turnValue},{verticalValue}\n"

    arduino.write(message.encode())

    print(message)

    time.sleep(0.05)