
import tkinter as tk
from tkinter import ttk, messagebox

from data.score_manager import ScoreManager
from gui.menu_screen import MenuScreen


class LeaderboardScreen(ttk.Frame):

    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller
        self.score_manager = ScoreManager()

        title = ttk.Label(
            self,
            text="Leaderboard",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=(35, 20))

        # Difficulty filter
        filter_frame = ttk.Frame(self)
        filter_frame.pack(pady=10)

        ttk.Label(
            filter_frame,
            text="Filter by difficulty:"
        ).pack(side="left", padx=5)

        self.difficulty_var = tk.StringVar(value="All")

        difficulty_menu = ttk.Combobox(
            filter_frame,
            textvariable=self.difficulty_var,
            values=["All", "Easy", "Medium", "Hard"],
            state="readonly",
            width=15
        )
        difficulty_menu.pack(side="left", padx=5)

        difficulty_menu.bind(
            "<<ComboboxSelected>>",
            self.refresh_leaderboard
        )

        # Leaderboard table
        columns = (
            "rank",
            "player",
            "difficulty",
            "score",
            "attempts",
            "time"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=15
        )

        headings = {
            "rank": "Rank",
            "player": "Player",
            "difficulty": "Difficulty",
            "score": "Score",
            "attempts": "Attempts",
            "time": "Time"
        }

        for column, heading in headings.items():
            self.tree.heading(column, text=heading)
            self.tree.column(column, anchor="center", width=110)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        back_button = ttk.Button(
            self,
            text="Back to Main Menu",
            command=lambda: self.controller.show_screen(MenuScreen)
        )
        back_button.pack(pady=15)

        self.refresh_leaderboard()

    def refresh_leaderboard(self, event=None):
        # Remove old rows
        for item in self.tree.get_children():
            self.tree.delete(item)

        difficulty = self.difficulty_var.get()

        if difficulty == "All":
            difficulty = None

        try:
            scores = self.score_manager.get_leaderboard(difficulty)

        except (OSError, ValueError) as error:
            messagebox.showerror(
                "Leaderboard Error",
                f"Could not load scores:\n{error}"
            )
            return

        for rank, score in enumerate(scores, start=1):
            elapsed = score["completion_time"]
            minutes = elapsed // 60
            seconds = elapsed % 60

            self.tree.insert(
                "",
                "end",
                values=(
                    rank,
                    score["player_name"],
                    score["difficulty"],
                    f'{score["score"]:.1f}',
                    score["attempts"],
                    f"{minutes:02}:{seconds:02}"
                )
            )
