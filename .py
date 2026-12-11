import tkinter as tk
import random

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x550")
root.configure(bg="#202A44")

# Scores
player_score = 0
computer_score = 0

# Game function
def play(player_choice):
    global player_score, computer_score

    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    player_label.config(text="Your Choice: " + player_choice)
    computer_label.config(text="Computer Choice: " + computer_choice)

    if player_choice == computer_choice:
        result_label.config(text="It's a Draw!", fg="yellow")

    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):

        result_label.config(text="You Win!", fg="lightgreen")
        player_score += 1

    else:
        result_label.config(text="You Lose!", fg="tomato")
        computer_score += 1

    score_label.config(
        text=f"Your Score: {player_score}   Computer Score: {computer_score}"
    )

# Reset function
def reset_game():
    global player_score, computer_score

    player_score = 0
    computer_score = 0

    player_label.config(text="Your Choice:")
    computer_label.config(text="Computer Choice:")
    result_label.config(text="Choose an option!", fg="white")
    score_label.config(text="Your Score: 0   Computer Score: 0")

# Title
title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 20, "bold"),
    bg="#202A44",
    fg="white"
)
title.pack(pady=25)

# Instructions
instruction = tk.Label(
    root,
    text="Choose your move!",
    font=("Arial", 14),
    bg="#202A44",
    fg="white"
)
instruction.pack(pady=10)

# Game buttons
tk.Button(root, text="ROCK", width=15, font=("Arial", 12, "bold"),
          bg="lightblue", command=lambda: play("Rock")).pack(pady=8)

tk.Button(root, text="PAPER", width=15, font=("Arial", 12, "bold"),
          bg="lightgreen", command=lambda: play("Paper")).pack(pady=8)

tk.Button(root, text="SCISSORS", width=15, font=("Arial", 12, "bold"),
          bg="pink", command=lambda: play("Scissors")).pack(pady=8)

# Display choices
player_label = tk.Label(root, text="Your Choice:", font=("Arial", 13),
                        bg="#202A44", fg="white")
player_label.pack(pady=10)

computer_label = tk.Label(root, text="Computer Choice:", font=("Arial", 13),
                          bg="#202A44", fg="white")
computer_label.pack(pady=5)

# Result
result_label = tk.Label(root, text="Choose an option!", font=("Arial", 17, "bold"),
                        bg="#202A44", fg="white")
result_label.pack(pady=15)

# Score
score_label = tk.Label(root, text="Your Score: 0   Computer Score: 0",
                       font=("Arial", 12, "bold"), bg="#202A44", fg="white")
score_label.pack(pady=10)

# Reset button
tk.Button(root, text="RESET GAME", width=15, font=("Arial", 11, "bold"),
          bg="orange", command=reset_game).pack(pady=10)

# Exit button
tk.Button(root, text="EXIT", width=15, font=("Arial", 11, "bold"),
          bg="red", fg="white", command=root.destroy).pack(pady=5)

# Run the game
root.mainloop()
