from djitellopy import Tello
import cv2
import pygame
import numpy as np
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

print("Battery:", tello.get_battery())

tello.streamon()

frame_read = tello.get_frame_read()

running = True
battery = tello.get_battery()
battery_timer = 0

button_font = pygame.font.SysFont("Arial", 24)

info_button = pygame.Rect(20, 20, 120, 50)

show_info = False

tello.get_height()
height = 0
height_timer = 0

drone_state = 'LANDED'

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
    window.blit(state_text, (x, 90))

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
        info_surface = pygame.Surface((350, 250))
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

    pygame.display.update()


tello.streamoff()
pygame.quit()