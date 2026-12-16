import tkinter as tk

def check():
    if memtry.get() == "" or memtryry.get() == "" or memtryryry.get() == "":
        zoom()
    else:
        lablebleble.config(fg="red", text="Thanks for Contract!")


def zoom():    
    def destiny():
        toot.destroy()
    toot = tk.Toplevel()
    toot.state("zoomed")
    toot.config(bg="black")
    lambel = tk.Label(toot, text="FILL ALL ENTRY", font=("Arial", 40), bg="#9900ff", fg="white")
    lambel.pack(pady=10)
    but = tk.Button(toot, text="BackToContract", font=(20), bg="dark red", fg="red", command=destiny)
    but.pack(pady=40)



root = tk.Tk()
root.title("Deed")
root.geometry("480x640")
root.config(bg="#000000")
root.resizable(False,False)

labebebe = tk.Label(root, text="AD CLUB", font=("Arial", 30), bg="#5E0101", fg="red")
labebebe.pack(pady=20)

labebe = tk.Label(root, text="Please, be good, Mortal", font=("Arial", 15), bg="#570101", fg="white")
labebe.pack()

labeb = tk.Label(root, text="YOur Name", font=("Arial", 10), bg="#570101", fg="white")
labeb.pack(pady=20)
memtry = tk.Entry(root, font=("Arial", 15), bg="#510F00", fg="#ff0000")
memtry.pack()

labe = tk.Label(root, text="Your Surname", font=("Arial", 10), bg="#570101", fg="white")
labe.pack(pady=20)
memtryry = tk.Entry(root, font=("Arial", 15), bg="#510F00", fg="#ff0000")
memtryry.pack()

labele = tk.Label(root, text="Your WISH", font=("Arial", 10), bg="#570101", fg="white")
labele.pack(pady=20)
memtryryry = tk.Entry(root, font=("Arial", 15), bg="#510F00", fg="#ff0000")
memtryryry.pack()

lablebleble = tk.Label(root, text="Please, fill all fields", font=("Arial", 20), bg="#310000", fg="#820000")
lablebleble.pack(pady=20)

button = tk.Button(root, font=(20), text="Confirm Deal", command=check)
button.configure(bg="dark red", fg="red")
button.pack(pady=10)









root.mainloop()
