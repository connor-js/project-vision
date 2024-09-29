import speech_recognition as sr
import pyautogui

def speechToText(use_microphone=True):
    # Initialize recognizer class (for recognizing the speech)
    r = sr.Recognizer()
    text = ""

    try:
        if use_microphone:
            # Use the microphone as the source for input
            with sr.Microphone() as source:
                print("Adjusting for ambient noise...")
                r.adjust_for_ambient_noise(source, duration=0.2)  # Adjust for background noise
                print("Listening...")
                audio = r.listen(source)  # Listen for the audio via the microphone

            # Using Google Speech Recognition to recognize the audio
            print("Recognizing...")
            text = r.recognize_google(audio)
            print(f"Recognized Text: {text}")

        # If text is captured, use pyautogui to type the text
        pyautogui.typewrite(text)

    except sr.RequestError as e:
        # Handle API error
        print(f"Could not request results from Google Speech Recognition service; {e}")
    except sr.UnknownValueError:
        # Handle the case where the speech is unintelligible
        print("Google Speech Recognition could not understand audio")
    except Exception as e:
        # Handle any other unexpected errors
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    speechToText(True)
