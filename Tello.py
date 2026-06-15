from djitellopy import Tello
import time
from square import square
tello = Tello()

tello.connect()

print("Battery:", tello.get_battery())

tello.takeoff()
time.sleep(5)
square()

tello.land()