import random
from random import choice

from database import DB
from tkinter import messagebox as mb

def get_random(mode):
    return random.randint(0, mode * 10)

class Game:
    def __init__(self, username, mode):
        self.username = username
        self.mode = mode
        self.rand_number = get_random(self.mode)
        self.score = 0
        self.turn = 0

    def guess(self, num, score_text, hint):
        db = DB()
        if num == self.rand_number:
            self.score += 1
            score_text.configure(text=f"Tries: {self.score}")
            if mb.askyesno("You won!", "Continue?"):
                self.game_again(score_text, hint)
            else:
                db.insert_value(self.username, self.score)
                exit(1)
        else:
            self.turn += 1
            self.score += 1
            score_text.configure(text=f"Tries: {self.score}")
            config_color = choice(["blue","yellow","green","red","purple","pink","black","orange","brown"])
            if num < self.rand_number:
                hint.configure(text="The riddled number is bigger", fg=config_color)
            elif num > self.rand_number:
                hint.configure(text="The riddled number is smaller", fg=config_color)
            if self.turn == 10:
                if self.rand_number % 2 == 0:
                    hint.configure(text="The riddled number is even", fg="red")
                else:
                    hint.configure(text="The riddled number is odd", fg="red")
            if self.turn == 20:
                if mb.askyesno("You didn't guess the number:", self.rand_number):
                    db.insert_value(self.username, self.score)
                    self.score = 0
                    self.game_again(score_text, hint)
                else:
                    db.insert_value(self.username, self.score)
                    exit(1)

    def game_again(self, score_text, hint):
        self.turn = 0
        self.score = 0
        self.rand_number = get_random(self.mode)
        score_text.configure(text=f"Tries: {self.score}")
        hint.configure(text="")
