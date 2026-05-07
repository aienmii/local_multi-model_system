import tkinter as tk
from gui.chat_panel import ChatPanel
from gui.sync_scroll import sync_scroll
from gui.dark_mode import apply_dark_mode

class AICompareApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AI Model Comparison")

        # Panels
        self.left = ChatPanel(self.root, "llama-3.1-8b-instant")
        self.right = ChatPanel(self.root, "mixtral-8x7b-instruct")

        self.left.grid(row=0, column=0, padx=10, pady=10)
        self.right.grid(row=0, column=1, padx=10, pady=10)

        # Input
        self.entry = tk.Entry(self.root, width=100)
        self.entry.grid(row=1, column=0, columnspan=2, pady=10)
        self.entry.bind("<Return>", lambda e: self.send())

        tk.Button(self.root, text="Send to Both", command=self.send).grid(row=2, column=0, columnspan=2)

        # Sync scroll
        sync_scroll([self.left.box, self.right.box])

        # Dark mode toggle
        tk.Button(self.root, text="Dark Mode", command=lambda: apply_dark_mode(self.root)).grid(row=3, column=0, columnspan=2)

    def send(self):
        text = self.entry.get().strip()
        if not text:
            return

        self.entry.delete(0, "end")

        self.left.add_user_message(text)
        self.right.add_user_message(text)

        self.left.generate_response()
        self.right.generate_response()

    def run(self):
        self.root.mainloop()
