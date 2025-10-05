import tkinter as tk
from tkinter import font
import random


class GuessingGame:


    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("450x300")
        self.root.resizable(False, False)


        self.font_title = font.Font(family="Helvetica", size=16, weight="bold")
        self.font_body = font.Font(family="Helvetica", size=12)
        self.font_feedback = font.Font(family="Helvetica", size=12, weight="bold")


        self.random_number = 0
        self.attempts = 0


        self.create_widgets()
        self.reset_game()

    def create_widgets(self):

        tk.Label(
            self.root, text="Welcome to the Number Guessing Game!",
            font=self.font_title, pady=10
        ).pack()


        tk.Label(
            self.root, text="I'm thinking of a number between 1 and 100.",
            font=self.font_body
        ).pack()


        input_frame = tk.Frame(self.root, pady=10)
        input_frame.pack()

        tk.Label(input_frame, text="Enter your guess:", font=self.font_body).pack(side=tk.LEFT, padx=5)
        self.guess_entry = tk.Entry(input_frame, width=10, font=self.font_body)
        self.guess_entry.pack(side=tk.LEFT)

        self.guess_entry.bind("<Return>", self.check_guess)


        self.guess_button = tk.Button(self.root, text="Guess 🤔", command=self.check_guess, font=self.font_body)
        self.guess_button.pack(pady=5)


        self.feedback_var = tk.StringVar(value="Good luck!")
        tk.Label(self.root, textvariable=self.feedback_var, font=self.font_feedback, pady=10).pack()


        self.attempts_var = tk.StringVar(value="Attempts: 0")
        tk.Label(self.root, textvariable=self.attempts_var, font=self.font_body).pack()


        self.play_again_button = tk.Button(self.root, text="Play Again 🔁", command=self.reset_game, font=self.font_body)


    def check_guess(self, event=None):

        try:
            user_guess = int(self.guess_entry.get())
        except ValueError:
            self.feedback_var.set("❌ Please enter a valid number.")
            return

        self.attempts += 1
        self.attempts_var.set(f"Attempts: {self.attempts}")

        if user_guess > self.random_number:
            self.feedback_var.set("Too high! Try again. 👇")
        elif user_guess < self.random_number:
            self.feedback_var.set("Too low! Try again. 👆")
        else:
            self.feedback_var.set(f"🎉 Congratulations! You guessed it in {self.attempts} attempts.")

            self.guess_button.pack_forget()
            self.play_again_button.pack(pady=5)


        self.guess_entry.delete(0, tk.END)

    def reset_game(self):
        """Resets the game to start a new round."""
        self.random_number = random.randint(1, 100)
        self.attempts = 0

        self.feedback_var.set("A new game has started. Good luck!")
        self.attempts_var.set("Attempts: 0")
        self.guess_entry.delete(0, tk.END)


        self.play_again_button.pack_forget()
        self.guess_button.pack(pady=5)


if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGame(root)
    root.mainloop()