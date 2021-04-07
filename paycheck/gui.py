"""Tiny tkinter GUI for the calculator."""
import threading
import tkinter as tk
from tkinter import ttk

from paycheck.cli import to_dict


def main():
    root = tk.Tk()
    root.title("paycheck")
    root.geometry("420x340")

    frm = ttk.Frame(root, padding=16)
    frm.pack(fill=tk.BOTH, expand=True)

    ttk.Label(frm, text="Brut mensuel:").grid(row=0, column=0, sticky="w")
    brut_var = tk.StringVar(value="3000")
    ttk.Entry(frm, textvariable=brut_var).grid(row=0, column=1, sticky="ew")

    cadre_var = tk.BooleanVar()
    ttk.Checkbutton(frm, text="Cadre", variable=cadre_var).grid(row=1, column=0, columnspan=2, sticky="w")

    result = tk.Text(frm, height=12)
    result.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=(8, 0))

    def compute_async():
        try:
            brut = float(brut_var.get())
        except ValueError:
            result.delete("1.0", tk.END)
            result.insert("1.0", "Brut invalide")
            return

        def worker():
            d = to_dict(brut, cadre_var.get())
            # schedule UI update on main thread
            root.after(0, lambda: _update(d))

        threading.Thread(target=worker, daemon=True).start()

    def _update(d):
        result.delete("1.0", tk.END)
        result.insert("1.0", "Net: {:.2f} EUR\nCotisations: {:.2f}".format(d["net"], d["total"]))

    ttk.Button(frm, text="Calculer", command=compute_async).grid(row=2, column=0, columnspan=2, pady=8)
    frm.columnconfigure(1, weight=1)
    frm.rowconfigure(3, weight=1)

    root.mainloop()


if __name__ == "__main__":
    main()
