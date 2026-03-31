import pyttsx3
engine = pyttsx3.init()

def audio_saver(text,location):
    # text = "Hello, this is a test saved to a file."
    engine.save_to_file(text, location)
    engine.runAndWait()
