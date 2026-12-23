import tkinter as tk
import random as rm
import datetime as dt
import os
import time
import json
import subprocess  
import sys   


def start_game():
    def clik(event):
        event.widget.config(bg="#900000", fg="red")
    def nclik(event):
        event.widget.config(bg="#300000", fg="white")
    def run_krot():
        krot_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "krot.py")
        subprocess.Popen([sys.executable, krot_path])
    game_root = tk.Toplevel()
    game_root.title("Big_choice")
    game_root.attributes("-fullscreen", True)
    game_root.config(bg="#1e0000")
    game_label = tk.Label(game_root, text="Choose Game", bg="#670000", fg="violet", font=("Arial", 30))
    game_label.grid(row=0, column=0, columnspan=3, pady=30)
    cards_data = [f"Game {i}" for i in range(1, 4)]
    row_index = 1
    col_index = 0
    for card_text in cards_data:
        card_btn = tk.Button(
            game_root, 
            text=card_text, 
            bg="#300000", fg="white", 
            font=("Arial", 16), 
            width=12, height=6,
            activebackground="#670000", activeforeground="red",
            relief="raised", bd=3
        )
        card_btn.grid(row=row_index, column=col_index, padx=20, pady=20)
        card_btn.bind("<Enter>", clik)
        card_btn.bind("<Leave>", nclik)

        if card_text == "Game 1":
            card_btn.config(command=run_krot)
        
        col_index += 1
        if col_index > 2:  
            col_index = 0  
            row_index += 1 
    for i in range(3):
        game_root.grid_columnconfigure(i, weight=1) 
    for i in range(1, row_index + 1):
        game_root.grid_rowconfigure(i, weight=1)
    exit_btn = tk.Button(game_root, text="Leave", bg="#670000", fg="white", 
                        font=("Arial", 14), command=game_root.destroy)
    exit_btn.grid(row=row_index + 1, column=0, columnspan=3, pady=20)

    game_root.mainloop()
