import tkinter as tk
import random as rm
import datetime as dt
import os
import time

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
		pass


main_root = tk.Tk()
main_root.config(bg="black")
main_root.title("Deal")
main_root.attributes("-fullscreen", True)
main_root.resizable(False, False)

main_label = tk.Label(main_root, text="Let`s Deal", font=("Arial", 30), bg="#640000", fg="red")
main_label.pack(ipady=20)

soul_label = tk.Label(main_root, text="Soul`s: 1", font=("Arial", 15), bg="#640000", fg="red")
soul_label.pack()

sub_main_label = tk.Label(main_root, text="Your Agree:", font=("Arial", 20), bg="#640000", fg="red")
sub_main_label.pack(pady=20)

main_entry = tk.Entry(main_root, font=("Arial", 20), bg="#640000", fg="red")
main_entry.pack()

main_button = tk.Button(main_root, text="Confirm", font=("Arial", 20), bg="#640000", fg="red", activebackground="white", activeforeground="green", command=main_check)
main_button.pack(pady=10)
main_button.bind("<Enter>", main_click)
main_button.bind("<Leave>", not_a_main_click)


sub_main_button = tk.Button(main_root, text="Leave...?", font=("Arial", 20), bg="#640000", fg="red", activebackground="white", activeforeground="red")
sub_main_button.pack(pady=15)
sub_main_button.bind("<Enter>", sub_main_click)
sub_main_button.bind("<Leave>", sub_not_a_main_click)



main_root.mainloop()
