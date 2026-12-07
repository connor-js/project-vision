# Project VISION

**Control a computer with just your face and voice.** Built as a team at a weekend hackathon (September 28–29, 2024),
for people who can't use a mouse or keyboard.

A webcam tracks your face with MediaPipe FaceMesh. Moving your head moves the cursor, winking clicks, and you type
by speaking. No hands needed.

**Demo video:** https://youtu.be/EJRQHUe3zcQ

## How it works
- **Head movement → cursor:** an eye landmark is tracked frame to frame, and its displacement (scaled and clamped to the screen) moves the mouse with PyAutoGUI (`prototypes/prjct-vsn/part1.py`)
- **Wink → click:** the left eye's openness is measured each frame. A short wink (0.2–0.5 s) is a click, and holding the eye closed longer presses and holds the button so you can drag (`part1.py`)
- **Speech → text:** Google Speech Recognition transcribes what you say and types it into whatever window has focus. "delete", "period" and "enter" work as voice commands (`prototypes/prjct-vsn/part2.py`)

## Demo game
To show the controls working, we built a small hands-free game in Pygame. An AI storyteller (GPT-4o-mini) puts
you in a survival scenario, you **draw a tool** with your head and eyes, a vision model names what you drew, and the
storyteller decides whether it saves you. Five successes wins (`main.py`, `scenario.py`, `drawing_canvas.py`,
`ImageInterpreter.py`, `gptTest.py`).

## Setup
```bash
pip install -r requirements.txt
```
Hands-free control needs a webcam. On macOS, also grant camera and accessibility permissions.
```bash
python prototypes/prjct-vsn/part1.py   # head-tracking cursor + wink clicks
python prototypes/prjct-vsn/part2.py   # speech-to-text typing
```
Demo game:
```bash
echo "OPENAI_API_KEY=sk-..." > .env
python main.py
```

## Project layout
```
prototypes/prjct-vsn/   hands-free control: part1.py (cursor + wink clicks), part2.py (voice typing), test*.py iterations
prototypes/             other hackathon experiments
main.py                 demo game: menu + entry point
scenario.py             scenario screen (story text, play/draw flow)
drawing_canvas.py       timed drawing canvas
ImageInterpreter.py     drawing → one-word object name (GPT-4o-mini vision)
gptTest.py              storyteller / judge loop
button.py, utility_functions.py
assets/                 images and fonts
```

## Tech
Python · MediaPipe · OpenCV · PyAutoGUI · SpeechRecognition · pyttsx3 · Pygame · OpenAI API
