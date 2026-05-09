import tkinter as tk
import random

symbols = ["🍒", "💰", "🔔", "🍋", "💎"]

# Initial game credit
play_credits = 10

root = tk.Tk()
root.title("Slot Machine 🎰")
root.geometry("300x450")

# Tkinter variables to track credits
play_var = tk.IntVar(value=play_credits)   # for playing
win_var = tk.IntVar(value=0)               # for winnings

# --- GUI Elements ---

# Label: Credits Left to Play
score_label = tk.Label(root, text=f"🎮 Play Credits: {play_var.get()}", font=("Arial", 14))
score_label.pack(pady=5)

# Label: Winning Points Earned
win_label = tk.Label(root, text=f"🏆 Winnings: {win_var.get()}", font=("Arial", 14))
win_label.pack(pady=5)

# Slot Symbols
slot1 = tk.Label(root, text="❔", font=("Arial", 40))
slot2 = tk.Label(root, text="❔", font=("Arial", 40))
slot3 = tk.Label(root, text="❔", font=("Arial", 40))

slot1.pack()
slot2.pack()
slot3.pack()

# Message Display
message = tk.Label(root, text="", font=("Arial", 14))
message.pack(pady=10)

# --- Function to Handle Spin ---
def spin():
    if play_var.get() <= 0:
        message.config(text="No more play credits! Game Over.")
        return

    # Deduct 1 play credit
    play_var.set(play_var.get() - 1)
    score_label.config(text=f"🎮 Play Credits: {play_var.get()}")
    message.config(text="Spinning...")

    # Delay for animation effect
    def show_result():
        slot_values = [random.choice(symbols) for _ in range(3)]
        slot1.config(text=slot_values[0])
        slot2.config(text=slot_values[1])
        slot3.config(text=slot_values[2])

        if slot_values[0] == slot_values[1] == slot_values[2]:
            message.config(text="🎉 JACKPOT! +5 winnings!")
            win_var.set(win_var.get() + 5)
        elif (slot_values[0] == slot_values[1] or
              slot_values[1] == slot_values[2] or
              slot_values[0] == slot_values[2]):
            message.config(text="😄 Two Match! +2 winnings!")
            win_var.set(win_var.get() + 2)
        else:
            message.config(text="😢 No match.")

        # Update winnings label
        win_label.config(text=f"🏆 Winnings: {win_var.get()}")

    root.after(500, show_result)

# --- Spin Button ---
spin_btn = tk.Button(root, text="SPIN 🎲", font=("Arial", 16), command=spin)
spin_btn.pack(pady=20)

# Start the GUI loop
root.mainloop()
