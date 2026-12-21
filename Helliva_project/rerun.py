import tkinter as tk
import random as rm
import datetime as dt
import os
import time
import json



def coward():
	poop = tk.Toplevel()
	poop.title("YOU - Coward")
	poop.attributes("-fullscreen", True)
	poop.config(bg="black")

def armagedon():
	main_root.config(bg="#1e0000")
	main_button.config(bg="#880000", fg="white")
	sub_main_button.config(bg="#880000", fg="white")
	sub_main_label.config(bg="#880000", fg="white")
	soul_label.config(bg="#880000", fg="white")
	main_label.config(bg="#FBFBFB", fg="#d903ff")
	main_entry.config(bg="#880000", fg="white")
	from game import start_game
	main_root.after(2000, start_game())




def main_click(event):
	main_button.config(bg="#FF0000", fg="white")

def not_a_main_click(event):
	main_button.config(bg="#640000", fg="red")

def sub_main_click(event):
	sub_main_button.config(bg="#192B00", fg="white")

def sub_not_a_main_click(event):
	sub_main_button.config(bg="#640000", fg="red")

def main_check():
	def check_main_click(event):
		check_button.config(bg="#FF0000", fg="white")
	def check_not_main_click(event):
		check_button.config(bg="#640000", fg="red")
	toplev_root = tk.Toplevel()
	toplev_root.title("!!!")
	toplev_root.attributes("-fullscreen", True)
	toplev_root.config(bg="black")
	toplev_root.resizable(False, False)
	if main_entry.get() == "":
		check_lab = tk.Label(toplev_root, text="Please, fill all field`s. Now", bg="#640000", fg="red", font=("sans-serif", 30))
		check_lab.pack(pady=10)
		check_button = tk.Button(toplev_root, text="Back to Contract", bg="#640000", fg="red", font=("Arial", 40), command=lambda: toplev_root.destroy(), activebackground="white", activeforeground="green")
		check_button.pack(pady=10)
		check_button.bind("<Enter>", check_main_click)
		check_button.bind("<Leave>", check_not_main_click)
	else:
		toplev_root.destroy()
		armagedon()
		user_name()
		main_label.config(text="Amazing...)")
		soul_label.config(text="Soul`s: 0")
		soul()
		sub_main_label.config(text=f"You`r name: {main_entry.get()}, Thank`s for buying.")

def currency():
	current = 0
	from krot import score
	from krot import score_label
	if score > 0 and score <= 10:
		current += 1
	elif score > 10 and score <= 20:
		current += 2
	elif score > 20 and score <= 50:
		current += 3
	else:
		score_label.config(text="CHEATER", fg="violet")

main_root = tk.Tk()
main_root.config(bg="black")
main_root.title("Deal")
main_root.attributes("-fullscreen", True)
main_root.resizable(False, False)

main_label = tk.Label(main_root, text="Let`s Deal", font=("Arial", 30), bg="#640000", fg="red")
main_label.pack(ipady=20)

soul_label = tk.Label(main_root, text="Soul`s: 1", font=("Arial", 15), bg="#640000", fg="red")
soul_label.pack()

sub_main_label = tk.Label(main_root, text="You`re Agree:", font=("Arial", 20), bg="#640000", fg="red")
sub_main_label.pack(pady=20)

main_entry = tk.Entry(main_root, font=("Arial", 20), bg="#640000", fg="red")
main_entry.pack()

main_button = tk.Button(main_root, text="Confirm", font=("Arial", 20), bg="#640000", fg="red", activebackground="white", activeforeground="green", command=main_check)
main_button.pack(pady=10)
main_button.bind("<Enter>", main_click)
main_button.bind("<Leave>", not_a_main_click)


sub_main_button = tk.Button(main_root, text="Leave...?", font=("Arial", 20), bg="#640000", fg="red", activebackground="white", activeforeground="red", command=coward)
sub_main_button.pack(pady=15)
sub_main_button.bind("<Enter>", sub_main_click)
sub_main_button.bind("<Leave>", sub_not_a_main_click)

#снизу функции для п части с игрульками:
def user_name():
	list = []
	list.append(main_entry.get())

def soul():
	trip = 0
	if soul_label == "Soul`s: 0":
		pass
	else:
		trip += 1

main_root.mainloop()
#kakashka eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeew 
