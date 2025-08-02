import tkinter as tk
import time
import random

# Load text
with open("words.txt", "r") as file:
    paragraphs = file.readlines()

class TypingTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")

        self.start_time = 0
        self.text_to_type = random.choice(paragraphs).strip()
        
        self.label = tk.Label(root, text="Typing Speed Test", font=("Helvetica", 18, "bold"))
        self.label.pack(pady=10)

        self.display_text = tk.Label(root, text=self.text_to_type, wraplength=600, justify="left", font=("Helvetica", 12))
        self.display_text.pack(padx=10, pady=10)

        self.input_text = tk.Text(root, height=5, width=70, font=("Helvetica", 12))
        self.input_text.pack(pady=10)
        self.input_text.bind("<KeyPress>", self.start_timer)

        self.result_label = tk.Label(root, text="", font=("Helvetica", 14))
        self.result_label.pack(pady=10)

        self.restart_button = tk.Button(root, text="Restart", command=self.restart)
        self.restart_button.pack()

    def start_timer(self, event):
        if self.start_time == 0:
            self.start_time = time.time()
        if event.keysym == "Return":
            self.calculate_results()

    def calculate_results(self):
        end_time = time.time()
        elapsed_time = end_time - self.start_time

        typed_text = self.input_text.get("1.0", "end-1c").strip()
        words = typed_text.split()
        wpm = round(len(words) / (elapsed_time / 60))

        correct_words = 0
        for typed, original in zip(typed_text.split(), self.text_to_type.split()):
            if typed == original:
                correct_words += 1

        accuracy = round((correct_words / len(self.text_to_type.split())) * 100, 2)

        self.result_label.config(text=f"WPM: {wpm} | Accuracy: {accuracy}%")
        self.input_text.config(state="disabled")

    def restart(self):
        self.start_time = 0
        self.text_to_type = random.choice(paragraphs).strip()
        self.display_text.config(text=self.text_to_type)
        self.input_text.config(state="normal")
        self.input_text.delete("1.0", "end")
        self.result_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = TypingTest(root)
    root.mainloop()
