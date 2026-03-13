import json
from vosk import Model, KaldiRecognizer
from app.config import SAMPLE_RATE
from app.punctuation import PunctuationEngine


class SpeechRecognizer:

    def __init__(self, model_path):

        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)

        self.punctuator = PunctuationEngine()

    def process(self, data):

        if self.recognizer.AcceptWaveform(data):

            result = json.loads(self.recognizer.Result())
            text = result.get("text", "")

            if text:
                text = self.punctuator.restore(text)

            return text, None

        partial = json.loads(self.recognizer.PartialResult())

        return None, partial.get("partial", "")