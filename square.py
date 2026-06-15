from djitellopy import Tello
import time
tello = Tello()

def square():
    tello.move_forward(100)
    tello.rotate_counter_clockwise(90)
    tello.move_forward(100)
    tello.rotate_counter_clockwise(90)
    tello.move_forward(100)
    tello.rotate_counter_clockwise(90)
    tello.move_forward(100)