def apply_dark_mode(root):
    root.configure(bg="#1e1e1e")
    for widget in root.winfo_children():
        try:
            widget.configure(bg="#1e1e1e", fg="white")
        except:
            pass
