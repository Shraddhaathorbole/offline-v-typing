import queue
import sounddevice as sd
from app.config import SAMPLE_RATE, CHANNELS, CHUNK

audio_queue = queue.Queue()


def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))


class AudioStream:

    def __init__(self):
        self.stream = None

    def start(self):

        self.stream = sd.RawInputStream(
            samplerate=SAMPLE_RATE,
            blocksize=CHUNK,
            dtype="int16",
            channels=CHANNELS,
            callback=audio_callback
        )

        self.stream.start()

    def stop(self):

        if self.stream:
            self.stream.stop()
            self.stream.close()