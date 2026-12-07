# Project VISION

A **hands-free survival game**, built as a team at a weekend hackathon (September 28–29, 2024).

An AI storyteller (GPT-4o-mini) puts you in a fantasy survival scenario. To survive, you **draw a tool** on a
canvas. A vision model works out what you drew, and the storyteller decides whether that tool gets you through
the scenario. Each level gets harder; five successes wins the game.

The prototypes explore playing with **no mouse at all**: a webcam tracks your face with MediaPipe to move the
cursor, double blinks toggle the pen, and speech recognition handles voice input. The goal was a game people
with limited hand mobility can play.

## Features
- **AI game master:** GPT-4o-mini generates progressively harder scenarios and judges the tool you chose (`gptTest.py`)
- **Drawing recognition:** your canvas is sent to GPT-4o-mini vision, which names the object in one word (`ImageInterpreter.py`)
- **Pygame UI:** main menu, scenario screen with auto-fitting wrapped text, timed 60-second drawing canvas (`main.py`, `scenario.py`, `drawing_canvas.py`)
- **Eye-tracking cursor (prototype):** MediaPipe FaceMesh landmarks → smoothed cursor movement; eye-aspect-ratio blink detection for clicks (`prototypes/prjct-vsn/part1.py`)
- **Voice input (prototype):** speech-to-text with Google Speech Recognition, text-to-speech with pyttsx3 (`prototypes/prjct-vsn/part2.py`)

## Setup
```bash
pip install -r requirements.txt
echo "OPENAI_API_KEY=sk-..." > .env
python main.py
```
The eye-tracking prototype needs a webcam (and on macOS, camera and accessibility permissions):
```bash
python prototypes/prjct-vsn/part1.py
```

## Project layout
```
main.py                 menu + game entry point
scenario.py             scenario screen (story text, play/draw flow)
drawing_canvas.py       timed drawing canvas, saves the drawing for recognition
ImageInterpreter.py     drawing → one-word object name (GPT-4o-mini vision)
gptTest.py              storyteller / judge loop
button.py, utility_functions.py
assets/                 images and fonts
prototypes/             hackathon experiments: eye tracking, blink clicks, voice, early scenario screens
```

## Tech
Python · Pygame · OpenAI API (GPT-4o-mini, vision) · MediaPipe · OpenCV · PyAutoGUI · SpeechRecognition · pyttsx3
