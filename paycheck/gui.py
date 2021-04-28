"""Tiny tkinter GUI for the calculator."""
import shutil
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import ttk

from paycheck.cli import to_dict


def _copy_to_clipboard(root, text):
    """Tk clipboard cleared on app exit on linux. Fallback to xclip when present."""
    if sys.platform.startswith("linux") and shutil.which("xclip"):
        p = subprocess.Popen(["xclip", "-selection", "clipboard"], stdin=subprocess.PIPE)
        p.communicate(input=text.encode("utf-8"))
        return
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()


def main():
    root = tk.Tk()
    root.title("paycheck")
    root.geometry("520x420")

    frm = ttk.Frame(root, padding=16)
    frm.pack(fill=tk.BOTH, expand=True)

    ttk.Label(frm, text="Brut mensuel:").grid(row=0, column=0, sticky="w")
    brut_var = tk.StringVar(value="3000")
    ttk.Entry(frm, textvariable=brut_var, width=12).grid(row=0, column=1, sticky="w")

    cadre_var = tk.BooleanVar()
    ttk.Checkbutton(frm, text="Cadre", variable=cadre_var).grid(row=1, column=0, columnspan=2, sticky="w")

    result_frame = ttk.Frame(frm)
    result_frame.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=(8, 0))
    result = tk.Text(result_frame, height=18, wrap=tk.NONE)
    sb = ttk.Scrollbar(result_frame, command=result.yview)
    result.configure(yscrollcommand=sb.set)
    result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    sb.pack(side=tk.RIGHT, fill=tk.Y)

    def compute_async():
        try:
            brut = float(brut_var.get())
        except ValueError:
            result.delete("1.0", tk.END)
            result.insert("1.0", "Brut invalide")
            return
        threading.Thread(target=lambda: root.after(0, lambda: _update(to_dict(brut, cadre_var.get()))), daemon=True).start()

    def _update(d):
        result.delete("1.0", tk.END)
        lines = ["{:<25} {:>10.2f} EUR".format(c["name"], c["amount"]) for c in d["cotisations"]]
        lines += ["-" * 40, "Total: {:.2f}".format(d["total"]), "Net:   {:.2f}".format(d["net"])]
        result.insert("1.0", "\n".join(lines))

    btn_frame = ttk.Frame(frm)
    btn_frame.grid(row=2, column=0, columnspan=2, pady=8)
    ttk.Button(btn_frame, text="Calculer", command=compute_async).pack(side=tk.LEFT, padx=4)
    ttk.Button(btn_frame, text="Copier",
               command=lambda: _copy_to_clipboard(root, result.get("1.0", tk.END))).pack(side=tk.LEFT, padx=4)

    frm.columnconfigure(1, weight=1)
    frm.rowconfigure(3, weight=1)
    root.mainloop()


if __name__ == "__main__":
    main()
