from ultralytics import YOLO

model = YOLO("yolov8n.pt")

print("Downloaded")

"""
# DJITelloPy – een Python-bibliotheek om een
DJI Tello-drone te besturen.
# OpenCV (cv2) – een bibliotheek voor beeld-
en videobewerking.
# Pygame – een bibliotheek voor het maken
van eenvoudige spellen en het verwerken
van toetsenbordinvoer.
# NumPy – een bibliotheek voor wiskundige
berekeningen en het werken met arrays.
# Ultralytics YOLO – een AI-bibliotheek
voor objectdetectie in afbeeldingen en
video's.
# Square is een apart bestand waarin ik een
functie heb gemaakt waarmee de drone een 
vierkant vliegt.

Hier maak ik maat van programa met de naam
‘Tello Controller’. Dan maak ik verbinding
met de drone. Dan installeer een YOLO library
voor AI-detectie van objecten. Krijg 
baterijstatus in de console. Maak verbinding
met de camera van de drone en begin met het
tonen van het beeld. Verder maak ik twee 
knopjes: een infotabel en een follow-modus.
"""