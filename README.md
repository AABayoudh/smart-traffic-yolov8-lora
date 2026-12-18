# Smart Traffic Light with Emergency-Vehicle Priority

A scale-model T-intersection where three webcams and a YOLOv8n model on a Raspberry Pi 4 spot ambulances and police cars, give their lane an immediate green light, and broadcast the light state over MQTT and LoRa to a test car that knows which light it is facing thanks to RFID tags on the road.

Bachelor's final-year project (PFE) carried out at **Lifeye, Tunis** · February – May 2024
Team: **Amen Allah Bayoudh** (team lead) and **Med Aziz Turki** · ISET Radès, Embedded & Mobile Systems

![The scale-model intersection](docs/images/intersection-overview.jpg)

## How it works

```mermaid
flowchart LR
    subgraph Pi["Raspberry Pi 4"]
        CAM["3 USB webcams<br/>one per lane"] --> DET["detection.py<br/>YOLOv8n, 1 process per camera"]
        DET -- "SMdetection: lane id" --> CTRL["traffic_controller.py<br/>light cycle + priority"]
        CTRL --> LEDS["3 traffic-light<br/>LED modules (GPIO)"]
    end
    CTRL -- "SMtraffic: e.g. RGR5" --> MQTT[("HiveMQ<br/>MQTT broker")]
    DET --> MQTT
    MQTT --> GW["ESP32 gateway<br/>MQTT → LoRa 868 MHz"]
    GW -. LoRa .-> CAR["Test car: ESP32 + LoRa<br/>+ RC522 RFID + 3 LEDs"]
    TAG["RFID tag at each<br/>lane entrance"] -.-> CAR
```

1. **Detection** – `raspberry-pi/detection.py` starts one process per camera (indexes 0, 2, 4). Each grabs 320×240 frames, runs YOLOv8n on every 7th frame and publishes its camera index on `SMdetection` when an ambulance or police car is detected with confidence above 0.8.
2. **Light control** – `raspberry-pi/traffic_controller.py` drives the three LED modules through GPIO. In the normal cycle each lane gets 3 s of yellow then 7 s of green. Every second it publishes the state on `SMtraffic`, for example `RGR5` = lane 1 red, lane 2 green, lane 3 red, 5 s left. A message on `SMdetection` gives the matching lane green for 10 s, then the cycle resumes.
3. **Gateway** – `esp32/gateway_mqtt_to_lora` subscribes to both topics and re-broadcasts every message over LoRa at 868 MHz.
4. **Test car** – `esp32/car_receiver_rfid` reads the RFID tag at the lane entrance, which tells the car which character of the message is its light, and mirrors that light (R/Y/G) on its own LEDs.

| Priority given to an emergency vehicle | Test car showing the light it faces |
|---|---|
| ![Ambulance priority](docs/images/ambulance-priority.jpg) | ![Test car](docs/images/test-car-green.jpg) |

## Hardware

| Part | Role |
|---|---|
| Raspberry Pi 4 (4 GB) | Detection, light control, MQTT client |
| 3 × USB webcams | One per lane of the T-intersection |
| 3 × traffic-light LED modules | The intersection lights |
| 2 × ESP32 + SX1276 LoRa (868 MHz) | Gateway and test-car receiver |
| MFRC522 RFID reader + 3 tags | Tells the car which lane it is in |
| I2C LCD | Emergency alert at the intersection |

## The model

- **Architecture:** YOLOv8n (Ultralytics 8.1), 640 px input, 100 epochs, 2 classes: `ambulance`, `police`.
- **Data:** 167 photos of toy emergency vehicles that we took ourselves and labelled in LabelImg ([samples](dataset-samples)).
- **Weights:** [`model/best.pt`](model/best.pt) · training curves and settings in [`model/training`](model/training).

![LabelImg annotation](docs/images/labelimg-annotation.jpg)

We also trained YOLOv5n, YOLOv5s and YOLOv3-tiny for comparison and tried ONNX export with int8 quantisation to speed up inference on the Pi, and kept YOLOv8n.

## Results and limitations

- **Latency on the Pi:** the first version ran the three cameras as threads and took 24–27 s to react. Moving to one process per camera, skipping frames and dropping the resolution to 320×240 brought it down to 4–8 s.
- **Training metrics are not a real test.** The validation split reused the training photos, so the reported mAP50 of 0.995 only shows that the model fits its own data.
- **Check on unseen images:** I later ran the model on 48 webcam frames that were never used for training. At the 0.8 threshold used on the Pi, the ambulance was detected in 26 of the 48 frames, and in 22 of the 31 frames where the toy sat on the desk rather than being held up to the camera. Most misses were tipped-over toys or occlusion by a larger van.

![Held-out webcam check: hits in green, a low-confidence detection in orange, misses without a box](docs/images/heldout-webcam-check.jpg)

What I would do next: build a proper held-out split, add photos of real vehicles, and run the model with NCNN or TensorRT on the edge device to cut latency further.

## Engineering notes

- **LoRa and RFID on the same SPI bus.** The first car firmware used the Heltec board library and the RC522 reader fought the LoRa radio for the bus. Switching to the `arduino-LoRa` library with explicit CS, reset and IRQ pins (`LoRa.setPins(18, 14, 26)`) fixed it. Both versions are kept in [`archive/heltec-first-version`](archive/heltec-first-version).
- **Threads versus processes.** Three YOLO loops in Python threads did not scale on the Pi's four cores; one process per camera did.
- **MQTT for the cloud link, LoRa for the last metres.** The intersection publishes over Wi-Fi to a public broker; the car only needs a cheap LoRa receiver, with no Wi-Fi.

## Repository layout

```
raspberry-pi/       detection.py, traffic_controller.py, requirements.txt
esp32/              gateway_mqtt_to_lora/, car_receiver_rfid/
model/              best.pt, data.yaml, training/ (curves, args, results.csv)
dataset-samples/    two labelled photos from our dataset
docs/               photos and the intersection study (French)
archive/            earlier versions: first light-cycle sketch, MQTT test, threaded controller, Heltec firmware
```

## Running it

On the Raspberry Pi:

```bash
cd raspberry-pi
pip install -r requirements.txt
MODEL_PATH=../model/best.pt python detection.py      # terminal 1
python traffic_controller.py                          # terminal 2
```

For the ESP32 sketches, set your Wi-Fi name, password and MQTT credentials in place of the `YOUR_...` placeholders, and replace the RFID tag UIDs in `car_receiver_rfid.ino` with your own cards.

## Credits

- **Amen Allah Bayoudh** – team lead, Raspberry Pi detection pipeline and light controller, MQTT and LoRa communication, RFID test car.
- **Med Aziz Turki** – dataset labelling and YOLOv8 training.
- Carried out during a final-year internship at Lifeye, Tunis.
