import tkinter as tk
from tkinter import filedialog
import threading

from app.audio import AudioStream, audio_queue
from app.recognizer import SpeechRecognizer
from app.exporter import save_txt, export_docx, export_pdf
from app.config import MODELS


class VoiceTypingGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Offline Voice Typing")
        self.root.geometry("1000x600")

        self.language = tk.StringVar(value="English")

        self.audio = None
        self.recognizer = None
        self.recording = False

        self.build_ui()
        self.load_model()

    def build_ui(self):

        tk.Label(
            self.root,
            text="OFFLINE VOICE TYPING",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        toolbar = tk.Frame(self.root)
        toolbar.pack(fill="x")

        tk.Label(toolbar, text="Language:", font=("Arial", 12)).pack(side="left", padx=10)

        tk.OptionMenu(
            toolbar,
            self.language,
            *MODELS.keys(),
            command=lambda _: self.load_model()
        ).pack(side="left")

        self.status = tk.Label(toolbar, text="Status: Idle")
        self.status.pack(side="right", padx=10)

        self.preview = tk.Label(self.root, text="", fg="gray")
        self.preview.pack()

        self.text = tk.Text(self.root, font=("Arial", 14))
        self.text.pack(fill="both", expand=True, padx=10, pady=10)

        btn = tk.Frame(self.root)
        btn.pack(pady=15)

        style = {
            "font": ("Arial", 13, "bold"),
            "width": 12,
            "height": 2
        }

        tk.Button(btn, text="Start", command=self.start, **style).pack(side="left", padx=8)
        tk.Button(btn, text="Stop", command=self.stop, **style).pack(side="left", padx=8)
        tk.Button(btn, text="Save TXT", command=self.save_txt, **style).pack(side="left", padx=8)
        tk.Button(btn, text="DOCX", command=self.save_docx, **style).pack(side="left", padx=8)
        tk.Button(btn, text="PDF", command=self.save_pdf, **style).pack(side="left", padx=8)
        tk.Button(btn, text="Clear", command=self.clear, **style).pack(side="left", padx=8)

    def load_model(self):

        model_path = MODELS[self.language.get()]
        self.recognizer = SpeechRecognizer(model_path)

    def start(self):

        if self.recording:
            return

        self.recording = True
        self.status.config(text="Listening 🎤")

        self.audio = AudioStream()
        self.audio.start()

        threading.Thread(target=self.listen, daemon=True).start()

    def stop(self):

        self.recording = False
        self.status.config(text="Idle")

        if self.audio:
            self.audio.stop()

    def listen(self):

        while self.recording:

            data = audio_queue.get()

            text, partial = self.recognizer.process(data)

            if text:

                self.root.after(
                    0,
                    lambda t=text: self.insert_text(t)
                )

            if partial:

                self.root.after(
                    0,
                    lambda p=partial: self.preview.config(text="🎤 " + p)
                )

    def insert_text(self, text):

        self.preview.config(text="")
        self.text.insert(tk.END, text + " ")
        self.text.see(tk.END)

    def clear(self):

        self.text.delete("1.0", tk.END)

    def save_txt(self):

        path = filedialog.asksaveasfilename(defaultextension=".txt")
        save_txt(self.text.get("1.0", tk.END), path)

    def save_docx(self):

        path = filedialog.asksaveasfilename(defaultextension=".docx")
        export_docx(self.text.get("1.0", tk.END), path)

    def save_pdf(self):

        path = filedialog.asksaveasfilename(defaultextension=".pdf")
        export_pdf(self.text.get("1.0", tk.END), path)