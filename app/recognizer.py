import json
from vosk import Model, KaldiRecognizer
from deepmultilingualpunctuation import PunctuationModel
from app.config import SAMPLE_RATE


class SpeechRecognizer:

    def __init__(self, model_path):

        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)

        # Load punctuation model once
        self.punctuator = PunctuationModel()

    def process(self, data):

        if self.recognizer.AcceptWaveform(data):

            result = json.loads(self.recognizer.Result())
            text = result.get("text", "")

            if text:
                text = self.punctuator.restore_punctuation(text)

            return text, None

        partial = json.loads(self.recognizer.PartialResult())

        return None, partial.get("partial", "")