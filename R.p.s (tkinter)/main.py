import tkinter as tk
import random

root = tk.Tk()
root.title("Rock Paper Scissors")

result_label = tk.Label(root, text="Choose your move!", font=("Arial", 14))
result_label.pack(pady=10)

def play(move):
    choices = ["rock", "paper", "scissors"]
    movei = random.choice(choices)

    if move == movei:
        outcome = "It's a tie!"
    elif (move == "rock" and movei == "scissors") or \
         (move == "paper" and movei == "rock") or \
         (move == "scissors" and movei == "paper"):
        outcome = "You win!"
    else:
        outcome = "You lose!"

    result_label.config(text=f"You chose {move}, computer chose {movei}.\n{outcome}")

for choice in ["rock", "paper", "scissors"]:
    btn = tk.Button(root, text=choice.capitalize(), width=15, height=2,
                    command=lambda c=choice: play(c))
    btn.pack(pady=5)

root.mainloop()