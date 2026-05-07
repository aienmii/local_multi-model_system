import tkinter as tk
from tkinter import scrolledtext
from core.chat_session import ChatSession
from core.streaming import stream_to_widget
from config.models import SUPPORTED_MODELS

class ChatPanel(tk.Frame):
    def __init__(self, parent, model):
        super().__init__(parent)

        self.session = ChatSession(model)

        # Model dropdown
        self.model_var = tk.StringVar(value=model)
        self.model_menu = tk.OptionMenu(self, self.model_var, *SUPPORTED_MODELS)
        self.model_menu.pack()

        # Chat box
        self.box = scrolledtext.ScrolledText(self, wrap=tk.WORD, width=50, height=30)
        self.box.pack(padx=5, pady=5)
        self.box.config(state="disabled")

        # Save button
        self.save_btn = tk.Button(self, text="Save History", command=self.save_history)
        self.save_btn.pack()

    def add_user_message(self, text):
        self.session.add_user(text)
        self._write(f"\nYou: {text}\n", "green")

    def generate_response(self):
        model = self.model_var.get()
        messages = self.session.messages

        def finish(reply):
            self.session.add_assistant(reply)

        stream_to_widget(model, messages, self.box, on_finish=finish)

    def _write(self, text, color):
        self.box.config(state="normal")
        self.box.insert("end", text)
        self.box.tag_add(color, "end-1c linestart", "end")
        self.box.tag_config(color, foreground=color)
        self.box.config(state="disabled")

    def save_history(self):
        path = self.session.save_history()
        self._write(f"\nSaved to {path}\n", "gray")
