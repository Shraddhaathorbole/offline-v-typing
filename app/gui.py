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
        self.root.geometry("900x550")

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
            font=("Arial", 20, "bold")
        ).pack()

        toolbar = tk.Frame(self.root)
        toolbar.pack(fill="x")

        tk.Label(toolbar, text="Language:").pack(side="left")

        tk.OptionMenu(
            toolbar,
            self.language,
            *MODELS.keys(),
            command=lambda _: self.load_model()
        ).pack(side="left")

        self.status = tk.Label(toolbar, text="Status: Idle")
        self.status.pack(side="right")

        self.preview = tk.Label(self.root, text="", fg="gray")
        self.preview.pack()

        self.text = tk.Text(self.root, font=("Arial", 14))
        self.text.pack(fill="both", expand=True)

        # Button frame
        btn = tk.Frame(self.root)
        btn.pack(pady=15)

        button_style = {
        "font": ("Arial", 13, "bold"),
        "width": 12,
        "height": 2,
        "bg": "#f0f0f0",
        "fg": "black",
        "activebackground": "#dcdcdc",
        "disabledforeground": "black"
        }

        self.start_btn = tk.Button(btn, text="Start", command=self.start, **button_style)
        self.start_btn.pack(side="left", padx=8)

        self.stop_btn = tk.Button(btn, text="Stop", command=self.stop, **button_style)
        self.stop_btn.pack(side="left", padx=8)

        self.save_btn = tk.Button(btn, text="Save TXT", command=self.save_txt, **button_style)
        self.save_btn.pack(side="left", padx=8)

        self.docx_btn = tk.Button(btn, text="DOCX", command=self.save_docx, **button_style)
        self.docx_btn.pack(side="left", padx=8)

        self.pdf_btn = tk.Button(btn, text="PDF", command=self.save_pdf, **button_style)
        self.pdf_btn.pack(side="left", padx=8)

        self.clear_btn = tk.Button(btn, text="Clear", command=self.clear, **button_style)
        self.clear_btn.pack(side="left", padx=8)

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