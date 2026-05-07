def sync_scroll(widgets):
    def on_scroll(*args):
        for w in widgets:
            w.yview(*args)
        return "break"

    for w in widgets:
        w.configure(yscrollcommand=lambda *args: None)
        w.bind("<MouseWheel>", lambda e: on_scroll("scroll", int(-1*(e.delta/120)), "units"))
