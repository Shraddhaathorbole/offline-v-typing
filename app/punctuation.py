from app.punctuation_rules import PUNCTUATION_RULES


class PunctuationEngine:

    def __init__(self):
        self.rules = PUNCTUATION_RULES

    def restore(self, text):

        if not text:
            return text

        words = text.strip().split()

        if not words:
            return text

        first_word = words[0].lower()
        last_word = words[-1].lower()

        # Capitalize first letter
        text = text.capitalize()

        # Question detection
        if first_word in self.rules["question_words"]:
            return text + "?"

        # Sentence ending detection
        if last_word in self.rules["sentence_end_words"]:
            return text + "."

        # Default punctuation
        return text + self.rules["default_end"]