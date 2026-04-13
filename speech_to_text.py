import speech_recognition as sr

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen_and_transcribe(self):
        with sr.Microphone() as source:
            print("Say something!")
            self.recognizer.adjust_for_ambient_noise(source) # Adjust for ambient noise
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return None

if __name__ == "__main__":
    stt = SpeechToText()
    while True:
        command = stt.listen_and_transcribe()
        if command and command.lower() == "stop":
            break
        elif command:
            print(f"Processed command: {command}")
