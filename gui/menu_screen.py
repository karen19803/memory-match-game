
import tkinter as tk
from tkinter import ttk


class MenuScreen(ttk.Frame):

    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller

        title = ttk.Label(
            self,
            text="Memory Match Game",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(100, 40))

        start_button = ttk.Button(
            self,
            text="Start Game",
            width=25,
            command=self.start_game
        )
        start_button.pack(pady=10)

        leaderboard_button = ttk.Button(
            self,
            text="Leaderboard",
            width=25,
            command=self.show_leaderboard
        )
        leaderboard_button.pack(pady=10)

        exit_button = ttk.Button(
            self,
            text="Exit",
            width=25,
            command=self.controller.destroy
        )
        exit_button.pack(pady=10)

    def start_game(self):
        from gui.setup_screen import SetupScreen

        self.controller.show_screen(SetupScreen)

    def show_leaderboard(self):
        from gui.leaderboard_screen import LeaderboardScreen

        self.controller.show_screen(LeaderboardScreen)
