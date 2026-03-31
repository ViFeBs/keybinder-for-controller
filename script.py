import pygame
import pydirectinput
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Nenhum controle detectado.")
    exit()

joystick = pygame.joystick.Joystick(0)
joystick.init()

print("Controle:", joystick.get_name())
print("R2 -> Espaço (segurar)")

L2_AXIS = 4  # normalmente 5 no DualSense
space_pressed = False

while True:
    pygame.event.pump()

    l2_value = joystick.get_axis(L2_AXIS)

    # Se pressionou
    if l2_value > 0.5:
        if not space_pressed:
            print("SPACE DOWN")
            pydirectinput.keyDown("space")
            space_pressed = True

    # Se soltou
    else:
        if space_pressed:
            print("SPACE UP")
            pydirectinput.keyUp("space")
            space_pressed = False

    time.sleep(0.01)