import threading
from core.groq_client import client

def stream_to_widget(model, messages, widget, on_finish=None):
    def run():
        stream = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True,
        )

        full_reply = ""

        for chunk in stream:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                text = delta.content
                full_reply += text

                widget.config(state="normal")
                widget.insert("end", text)
                widget.see("end")
                widget.config(state="disabled")

        if on_finish:
            on_finish(full_reply)

    threading.Thread(target=run).start()
