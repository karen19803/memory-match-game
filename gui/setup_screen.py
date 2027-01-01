
import tkinter as tk
from tkinter import ttk, messagebox

from game.difficulty import Difficulty
from gui.menu_screen import MenuScreen

from game.game_factory import create_game
from gui.game_screen import GameScreen

class SetupScreen(ttk.Frame):

    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller

        title = ttk.Label(
            self,
            text="Game Setup",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(80, 30))

        # Player name
        name_label = ttk.Label(self, text="Enter your name:")
        name_label.pack(pady=5)

        self.name_var = tk.StringVar()

        name_entry = ttk.Entry(
            self,
            textvariable=self.name_var,
            width=30
        )
        name_entry.pack(pady=5)

        # Difficulty selection
        difficulty_label = ttk.Label(
            self,
            text="Choose difficulty:"
        )
        difficulty_label.pack(pady=(20, 5))

        self.difficulty_var = tk.StringVar(
            value=Difficulty.EASY.value
        )

        difficulty_menu = ttk.Combobox(
            self,
            textvariable=self.difficulty_var,
            values=[difficulty.value for difficulty in Difficulty],
            state="readonly",
            width=27
        )
        difficulty_menu.pack(pady=5)

        # Buttons
        start_button = ttk.Button(
            self,
            text="Start",
            width=20,
            command=self.start_game
        )
        start_button.pack(pady=(30, 10))

        back_button = ttk.Button(
            self,
            text="Back",
            width=20,
            command=self.go_back
        )
        back_button.pack(pady=5)

    def start_game(self):
        player_name = self.name_var.get().strip()

        if not player_name:
            messagebox.showerror(
                "Invalid Name",
                "Please enter your name."
            )
            return

        difficulty = Difficulty(self.difficulty_var.get())

        game_engine = create_game(difficulty)

        self.controller.show_screen(
            GameScreen,
            player_name=player_name,
            game_engine=game_engine
        )

    def go_back(self):
        self.controller.show_screen(MenuScreen)
