import json
import os
from vosk import Model, KaldiRecognizer
from deepmultilingualpunctuation import PunctuationModel
from app.config import SAMPLE_RATE


# Load punctuation model once (heavy model)
PUNCTUATOR = PunctuationModel()


class SpeechRecognizer:

    def __init__(self, model_path, enable_punctuation=True):

        self.enable_punctuation = enable_punctuation

        # Resolve absolute model path
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.model_path = os.path.join(base_dir, model_path)

        print(f"Loading Vosk model from: {self.model_path}")

        # Load speech model
        self.model = Model(self.model_path)

        # Create recognizer
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)

        # Enable word timestamps (helps recognition accuracy)
        self.recognizer.SetWords(True)

    def process(self, data):
        """
        Process incoming audio chunk
        Returns:
            final_text, partial_text
        """

        if self.recognizer.AcceptWaveform(data):

            try:
                result = json.loads(self.recognizer.Result())
            except json.JSONDecodeError:
                return None, None

            text = result.get("text", "").strip()

            if text and self.enable_punctuation:
                text = PUNCTUATOR.restore_punctuation(text)

            return text, None

        else:

            try:
                partial = json.loads(self.recognizer.PartialResult())
            except json.JSONDecodeError:
                return None, None

            return None, partial.get("partial", "")