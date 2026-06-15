from djitellopy import Tello
import cv2
import pygame
import numpy as np
from ultralytics import YOLO

from square import square

WINDOW_WIDTH = 960
WINDOW_HEIGHT = 720

pygame.init()
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Tello Controller")

tello = Tello()
tello.connect()

model = YOLO("yolov8n.pt")

print("Battery:", tello.get_battery())

tello.streamon()

frame_read = tello.get_frame_read()

running = True
battery = tello.get_battery()
battery_timer = 0

button_font = pygame.font.SysFont("Arial", 24)

info_button = pygame.Rect(20, 20, 120, 50)
follow_button = pygame.Rect(160, 20, 140, 50)

follow_mode = False
show_info = False

tello.get_height()
height = 0
height_timer = 0

drone_state = 'LANDED'

frame_counter = 0
results = []

while running:
    lr = 0
    fb = 0
    ud = 0
    yaw =0

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False


        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            running = False

        # TAKEOFF
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                tello.takeoff()
                drone_state = "FLYING"
        #ShowInfo
        if event.type == pygame.MOUSEBUTTONDOWN:
            if info_button.collidepoint(event.pos):
                show_info = not show_info

            if follow_button.collidepoint(event.pos):
                follow_mode = not follow_mode
        # LAND
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l:
                tello.land()
                drone_state = "LANDED"

    if keys[pygame.K_o]:
        square()

    if keys[pygame.K_w]:
        fb = 50

    if keys[pygame.K_s]:
        fb = -50

    if keys[pygame.K_a]:
        lr = -50

    if keys[pygame.K_d]:
        lr = 50

    if keys[pygame.K_UP]:
        ud = 50

    if keys[pygame.K_DOWN]:
        ud = -50

    if keys[pygame.K_LEFT]:
        yaw = -50

    if keys[pygame.K_RIGHT]:
        yaw = 50

    frame = frame_read.frame

    frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

    frame_counter += 1

    if frame_counter % 3 == 0:
        results = model(frame, verbose=False)

    largest_person = None
    largest_area = 0

    for result in results:

        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0]

            x1 = int(x1)
            y1 = int(y1)
            x2 = int(x2)
            y2 = int(y2)

            confidence = float(box.conf[0])

            class_id = int(box.cls[0])

            label = model.names[class_id]

            if label != "person":
                continue

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"{label} {confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            person_height = y2 - y1

            if person_height > largest_area:
                largest_area = person_height
                largest_person = (x1, y1, x2, y2)

    if largest_person:
        x1, y1, x2, y2 = largest_person

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        frame_center_y = frame.shape[0] // 2
        error_y = cy - frame_center_y

        person_height = y2 - y1

        cv2.circle(frame, (cx, cy), 6, (0, 0, 255), -1)
        frame_center_x = frame.shape[1] // 2
        error_x = cx - frame_center_x
        cv2.putText(
            frame,
            f"H: {person_height}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2
        )

        if follow_mode:
            """
            if abs(error_x) < 60:
                yaw = 0
            """
            if error_x > 80:
                yaw = 30

            elif error_x < -80:
                yaw = -30

            else:
                yaw = 0

            if person_height < 500:
                fb = 30

            elif person_height > 600:
                fb = -30

            else:
                fb = 0
            """
            if abs(error_y) < 30:
                ud = 0
            else:
                ud = int(error_y * 0.12)
                ud = max(-30, min(30, ud))
            """

    frame = np.rot90(frame)

    frame = pygame.surfarray.make_surface(frame)

    window.blit(frame, (0, 0))


    battery_timer += 1
    height_timer += 1
    if battery_timer > 30:
        battery = tello.get_battery()
        battery_timer = 0

    if height_timer > 30:
        height = tello.get_height()
        height_timer = 0

    if battery < 30:
        colors = (255, 0 ,0)
    elif battery < 70:
        colors = (255, 255, 0)
    else:
        colors = (0, 255, 0)
    battery_text = font.render(
        f"Battery: {battery}%",
        True,
        colors
    )

    if battery <= 15 and drone_state == "FLYING":
        print('Low battery landing...')
        tello.land()
        drone_state = 'LANDED'

    height_text = font.render(
        f"Height: {height}m",
        True,
        (255,255,255)
    )

    if drone_state == "FLYING":
        color = (0, 255, 0)
    elif drone_state == "LANDED":
        color = (255, 0, 0)
    else:
        color = (255, 255, 0)

    state_text = font.render(
        f"STATE: {drone_state}",
        True,
        color,

    )

    fps = clock.get_fps()

    fps_text = font.render(
        f"FPS: {fps:.1f}",
        True,
        (255, 255, 255)
    )

    """text_width_battery = battery_text.get_width()
    window.blit(
        battery_text,
        (WINDOW_WIDTH - text_width_battery - 20, 20)
    )
    text_width_height = height_text.get_width()
    window.blit(
        height_text,
        (WINDOW_WIDTH - text_width_height - 20, 45)
    )
    text_width_state = state_text.get_width()
    window.blit(
        state_text,
        (WINDOW_WIDTH - text_width_state - 20, 75)
    )"""

    x = WINDOW_WIDTH - 220

    window.blit(battery_text, (x, 20))
    window.blit(height_text, (x, 55))
    window.blit(fps_text, (x, 90))
    window.blit(state_text, (x, 120))

    clock.tick(30)
    tello.send_rc_control(lr, fb, ud, yaw)
    pygame.draw.rect(window, (50, 50, 50), info_button)
    pygame.draw.rect(window, (255, 255, 255), info_button, 2)

    button_text = "CLOSE" if show_info else "INFO"

    info_text = button_font.render(
        button_text,
        True,
        (255, 255, 255)
    )
    window.blit(
        info_text,
        (
            info_button.x + (info_button.width - info_text.get_width()) // 2,
            info_button.y + (info_button.height - info_text.get_height()) // 2
        )
    )

    if show_info:
        info_surface = pygame.Surface((250, 270))
        info_surface.set_alpha(220)
        info_surface.fill((20, 20, 20))

        controls = [
            "SPACE - Takeoff",
            "L - Land",
            "O - Square",
            "W/S - Forward/Back",
            "A/D - Left/Right",
            "UP/DOWN - Up/Down",
            "LEFT/RIGHT - Rotate",
            "ESC - Exit"
        ]

        for i, text in enumerate(controls):
            txt = button_font.render(text, True, (255, 255, 255))
            info_surface.blit(txt, (20, 20 + i * 30))

        window.blit(info_surface, (20, 90))

    pygame.draw.rect(window, (50, 50, 50), follow_button)
    pygame.draw.rect(window, (255, 255, 255), follow_button, 2)

    follow_text = button_font.render(
        "FOLLOW ON" if follow_mode else "FOLLOW OFF",
        True,
        (255, 255, 255)
    )

    window.blit(
        follow_text,
        (
            follow_button.x + (follow_button.width - follow_text.get_width()) // 2,
            follow_button.y + (follow_button.height - follow_text.get_height()) // 2
        )
    )

    pygame.display.update()


tello.streamoff()
pygame.quit()