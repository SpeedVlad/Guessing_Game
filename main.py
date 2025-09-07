from tkinter import *
from database import DB
from guessing import Game
from rd_button import RdButton
from tkinter import messagebox as mb
screen = Tk()
screen.geometry("800x800")
screen.title("Guessing")
screen.resizable(False, False)
Label(text="Casino", font=("Arial", 25)).place(x=365, y=10)
modes = ["easy", "medium", "hard"]
i_mode = IntVar()
i_mode.set(-1)
desc = Label(font=("Arial", 15))
desc.place(x=350, y=280)
var = IntVar()
var.set(0)
RdButton(lambda: radio_check(modes[0]), modes[0], 280, 60, var)
RdButton(lambda: radio_check(modes[1]), modes[1], 370, 60, var)
RdButton(lambda: radio_check(modes[2]), modes[2], 480, 60, var)
Label(text="Write your nickname", font=("Arial", 15)).place(x=340, y=130)
entry = Entry(font=("Arial", 20))
entry.place(x=270, y=160)
Button(text="Start", font=("Arial", 15), width=27, command=lambda: start_game()).place(x=270, y=210)
score_text = Label(text="Score: 0", font=("Arial", 15))
score_text.place(x=650, y=20)
score_text.configure(text=f"Tries: 0")
Label(text="TOP 10", font=("Arial", 15)).place(x=10, y=30)
listbox = Listbox(font=("Arial", 15), width=15, height=10)
listbox.place(x=10, y=60)
hint = Label(font=("Arial", 15), fg="red")
hint.place(x=270, y=500)
Label(text=f"EASY - number chosen 0 - 50\n"
           f"MEDIUM - number chosen 0 - 100\n"
           f"HARD - number chosen 0 - 1000", font=("Arial", 15)).place(x=270, y=600)
def radio_check(mode):
    desc.configure(text="Picked " + mode)
    if mode == "easy":
        i_mode.set(5)
    if mode == "medium":
        i_mode.set(10)
    if mode == "hard":
        i_mode.set(100)
def start_game():
    username = entry.get()
    if username == "":
        mb.showwarning("Input warning", "Write nickname!")
    elif i_mode.get() == -1:
        mb.showwarning("Mode warning", "Choose difficulty")
    else:
        game = Game(username, i_mode.get())
        Label(text=f"{username.capitalize()}, think of a number", font=("Arial", 20)).place(x=280, y=320)
        entry.delete(0, END)
        number_entry = Entry(font=("Arial", 20))
        number_entry.place(x=270, y=370)
        Button(
            text="Guess!",
            font=("Arial", 15),
            width=27,
            command=lambda: game.guess(int(number_entry.get()), score_text, hint)
    ).place(x=270, y=430)
db = DB()
if len(db.select_values()) != 0:
    for item in db.select_values():
        listbox.insert(0, f"{item[0]} -> {item[1]}")
screen.mainloop()