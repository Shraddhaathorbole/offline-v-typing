import tkinter as tk
from app.gui import VoiceTypingGUI


def start_app():

    root = tk.Tk()
    VoiceTypingGUI(root)
    root.mainloop()