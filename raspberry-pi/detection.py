"""Emergency-vehicle detection on the Raspberry Pi 4.

One process per webcam (camera indexes 0, 2, 4 = the three lanes of the T-intersection).
Each process runs the YOLOv8n model on every 7th frame at 320x240 and publishes the
camera index to the MQTT topic `SMdetection` when an ambulance or police car is seen.

Smart Traffic PFE 2024 - Med Aziz Turki & Amen Allah Bayoudh.
"""
import os
import multiprocessing
import cv2
from ultralytics import YOLO
import paho.mqtt.client as mqtt
import random

def connect_mqtt():
    client_id = "Trafficam" + str(random.randint(0, 1000))  # Generate client ID with pub prefix randomly
    client = mqtt.Client(client_id)
    client.connect("broker.hivemq.com", 1883)
    return client

MODEL_PATH = os.environ.get('MODEL_PATH', '../model/best.pt')

client = connect_mqtt()

def camera_process(camera_id):
    # Initialize the YOLO model
    model_path = MODEL_PATH
    model = YOLO(model_path)  # Load a custom model

    # Threshold for detection
    threshold = 0.8

    # Initialize the camera
    cam = cv2.VideoCapture(camera_id)
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

    # Counter for skipping frames
    frame_skip_counter = 0
    frame_skip_interval = 7  # Detect objects every 7 frames, adjust as needed

    # Main loop
    while True:
        # Capture frame-by-frame
        ret, frame = cam.read()
        if not ret:
            break

        # Skip frames if needed
        frame_skip_counter += 1
        if frame_skip_counter < frame_skip_interval:
            continue
        else:
            frame_skip_counter = 0  # Reset the frame skip counter

        # Detect objects in the frame
        results = model(frame)[0]

        # Check for detections above the threshold
        for result in results.boxes.data.tolist():
            score = result[4]
            if score > threshold:
                client.publish("SMdetection", str(camera_id))


def start_processes():
    processes = []
    for camera_id in [0, 2, 4]:
        p = multiprocessing.Process(target=camera_process, args=(camera_id,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

if __name__ == "__main__":
    start_processes()
