import time
from config.settings import HISTORY_DIR

class ChatSession:
    def __init__(self, model):
        self.model = model
        self.messages = [{"role": "system", "content": "You are model " + model}]

    def add_user(self, text):
        self.messages.append({"role": "user", "content": text})

    def add_assistant(self, text):
        self.messages.append({"role": "assistant", "content": text})

    def save_history(self):
        filename = f"{HISTORY_DIR}/{self.model}_{int(time.time())}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            for msg in self.messages:
                f.write(f"{msg['role']}: {msg['content']}\n")
        return filename
