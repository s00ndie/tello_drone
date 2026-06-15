
import time

def square(tello):
    tello.takeoff()
    time.sleep(2)
    tello.move_forward(100)
    time.sleep(2)
    tello.rotate_clockwise(90)
    time.sleep(2)
    tello.move_forward(100)
    time.sleep(2)
    tello.rotate_clockwise(90)
    time.sleep(2)
    tello.move_forward(100)
    time.sleep(2)
    tello.rotate_clockwise(90)
    time.sleep(2)
    tello.move_forward(100)
    time.sleep(2)
    tello.rotate_clockwise(90)
    time.sleep(2)
    tello.land()