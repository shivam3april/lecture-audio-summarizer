import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

from main import process_lecture
from exporter import build_report, save_pdf, save_txt

LENGTHS = {"Short": 3, "Medium": 5, "Detailed": 8}


class App:
    def __init__(self, root):
        self.root = root
        self.audio_path = None
        self.result = None

        root.title("Lecture Audio Summarizer")
        root.geometry("820x620")

        top = tk.Frame(root)
        top.pack(fill="x", padx=10, pady=10)
        tk.Button(top, text="Choose Audio", command=self.choose_file).pack(side="left")
        self.file_label = tk.Label(top, text="No file selected")
        self.file_label.pack(side="left", padx=10)

        options = tk.Frame(root)
        options.pack(fill="x", padx=10)
        tk.Label(options, text="Summary length:").pack(side="left")
        self.length_var = tk.StringVar(value="Medium")
        ttk.Combobox(options, textvariable=self.length_var, values=list(LENGTHS),
                     state="readonly", width=10).pack(side="left", padx=5)
        self.run_btn = tk.Button(options, text="Summarize", command=self.start)
        self.run_btn.pack(side="left", padx=15)
        self.pdf_btn = tk.Button(options, text="Save PDF", state="disabled",
                                 command=lambda: self.save("pdf"))
        self.pdf_btn.pack(side="left")
        self.txt_btn = tk.Button(options, text="Save TXT", state="disabled",
                                 command=lambda: self.save("txt"))
        self.txt_btn.pack(side="left", padx=5)

        self.status = tk.Label(root, text="Ready", anchor="w")
        self.status.pack(fill="x", padx=10, pady=5)

        self.output = scrolledtext.ScrolledText(root, wrap="word")
        self.output.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def choose_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("Audio files", "*.mp3 *.wav *.m4a *.mp4 *.flac"),
                       ("All files", "*.*")])
        if path:
            self.audio_path = path
            self.file_label.config(text=os.path.basename(path))

    def start(self):
        if not self.audio_path:
            messagebox.showwarning("No file", "Please choose an audio file first.")
            return
        self.run_btn.config(state="disabled")
        self.status.config(text="Processing... this may take a few minutes")
        sentences = LENGTHS[self.length_var.get()]
        # run in a thread so the window doesn't freeze
        threading.Thread(target=self.worker, args=(sentences,), daemon=True).start()

    def worker(self, sentences):
        try:
            result = process_lecture(self.audio_path, num_sentences=sentences)
            self.root.after(0, self.show_result, result)
        except Exception as e:
            message = str(e)
            self.root.after(0, self.show_error, message)

    def show_result(self, result):
        self.result = result
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, build_report(result))
        self.status.config(text="Done!")
        self.run_btn.config(state="normal")
        self.pdf_btn.config(state="normal")
        self.txt_btn.config(state="normal")

    def show_error(self, message):
        self.status.config(text="Error")
        self.run_btn.config(state="normal")
        messagebox.showerror("Error", message)

    def save(self, kind):
        ext = ".pdf" if kind == "pdf" else ".txt"
        path = filedialog.asksaveasfilename(defaultextension=ext)
        if path:
            (save_pdf if kind == "pdf" else save_txt)(self.result, path)
            messagebox.showinfo("Saved", f"Saved to {path}")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()