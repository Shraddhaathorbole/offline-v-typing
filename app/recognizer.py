import json
from vosk import Model, KaldiRecognizer
from app.config import SAMPLE_RATE

class SpeechRecognizer:

    def __init__(self, model_path):

        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)

    def process(self, data):

        if self.recognizer.AcceptWaveform(data):

            result = json.loads(self.recognizer.Result())
            return result.get("text", ""), None

        partial = json.loads(self.recognizer.PartialResult())

        return None, partial.get("partial", "")