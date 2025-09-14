# Real-Time Emotion Detection with Arduino LED Feedback

This project detects human facial emotions in real-time using your webcam and Python, then communicates the detected emotion to an Arduino board, which lights up a corresponding LED. The supported emotions are **happy**, **neutral**, **sad**, and **surprise**.

## Features

- Real-time facial emotion detection using DeepFace and OpenCV.
- Maps detected emotions to four categories: happy, neutral, sad, and surprise.
- Sends the detected emotion to an Arduino via serial communication.
- Arduino lights up a specific LED based on the received emotion.

## Project Structure

```
arduino_led_control.ino      # Arduino code for LED control
main.py                     # Main Python script for emotion detection
requirements.txt            # Python dependencies
src/
  color_map.py              # Maps emotions to colors for display
  emotion_map.py            # Maps model emotions to four categories
Readme.md                   # Project documentation
```

## Requirements

- Python 3.7+
- Arduino board (Uno, Nano, etc.)
- LEDs and resistors connected to Arduino pins 2, 3, 4, and 5
- Webcam

Install Python dependencies:

```sh
pip install -r requirements.txt
```

## How to Run

1. **Upload Arduino Code:**
   - Connect your Arduino to your computer.
   - Open `arduino_led_control.ino` in the Arduino IDE.
   - Upload the code to your Arduino board.

2. **Connect LEDs:**
   - Connect four LEDs (with resistors) to Arduino pins 2, 3, 4, and 5 for happy, neutral, sad, and surprise, respectively.

3. **Run the Python Script:**
   - Make sure your Arduino is connected and note the serial port (e.g., `COM3` on Windows).
   - If needed, update the `ARDUINO_PORT` variable in `main.py` to match your Arduino's port.
   - Start the emotion detection:

     ```sh
     python main.py
     ```

   - A window will open showing the webcam feed with detected emotions.
   - Press `q` to quit.

## How It Works

- The Python script uses OpenCV to capture video frames and DeepFace to analyze facial emotions.
- Detected emotions are mapped to one of four categories.
- When an emotion is stable for a few seconds, the script sends the emotion name (e.g., `HAPPY`) over serial to the Arduino.
- The Arduino listens for incoming messages and lights up the corresponding LED.

## Notes

- Make sure the baud rate in both the Arduino code and `main.py` matches (default is 9600).
- The project is designed for real-time emotion detection and may not be 100% accurate.
- Ensure proper lighting and camera angle for best results.
