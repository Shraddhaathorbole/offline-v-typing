import pyaudio
import queue
from app.config import SAMPLE_RATE, CHANNELS, CHUNK

audio_queue = queue.Queue()

def audio_callback(in_data, frame_count, time_info, status):
    audio_queue.put(in_data)
    return (None, pyaudio.paContinue)

class AudioStream:

    def __init__(self):
        self.audio = pyaudio.PyAudio()
        self.stream = None

    def start(self):

        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=CHUNK,
            stream_callback=audio_callback
        )

        self.stream.start_stream()

    def stop(self):

        if self.stream:
            self.stream.stop_stream()
            self.stream.close()

        self.audio.terminate()