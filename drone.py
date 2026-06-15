from djitellopy import Tello

tello = Tello()

def connect():
    tello.connect()
    print("Battery:", tello.get_battery())

def takeoff():
    tello.takeoff()

def land():
    tello.land()

def control(lr, fb, ud, yaw):
    tello.send_rc_control(lr, fb, ud, yaw)

def start_stream():
    tello.streamon()
    return tello.get_frame_read()

def stop_stream():
    tello.streamoff()