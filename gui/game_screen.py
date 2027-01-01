
import tkinter as tk
from tkinter import ttk

from game.card import CardState
from game.difficulty import get_difficulty_settings


class GameScreen(ttk.Frame):

    def __init__(self, parent, controller, player_name, game_engine):
        super().__init__(parent)

        self.controller = controller
        self.player_name = player_name
        self.game_engine = game_engine

        self.mismatch_after_id = None
        self.card_buttons = []

        self.timer_after_id = None
        self.stats_vars = {}

        title = ttk.Label(
            self,
            text="Memory Match Game",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(30, 15))

        player_label = ttk.Label(
            self,
            text=f"Player: {self.player_name}",
            font=("Arial", 14)
        )
        player_label.pack(pady=5)

        difficulty_label = ttk.Label(
            self,
            text=f"Difficulty: {self.game_engine.difficulty.value}",
            font=("Arial", 14)
        )
        difficulty_label.pack(pady=5)

        self.stats_frame = ttk.Frame(self)
        self.stats_frame.pack(pady=15)

        stats = [
            ("Time", "00:00"),
            ("Attempts", "0"),
            ("Matched Pairs", "0"),
            ("Remaining Pairs", "0"),
            ("Score", "0")
        ]

        for index, (name, initial_value) in enumerate(stats):
            label = ttk.Label(
                self.stats_frame,
                text=f"{name}: {initial_value}",
                font=("Arial", 12)
            )

            label.grid(
                row=index // 3,
                column=index % 3,
                padx=15,
                pady=5
            )

            self.stats_vars[name] = label

        self.board_frame = ttk.Frame(self)
        self.board_frame.pack(pady=30)

        controls_frame = ttk.Frame(self)
        controls_frame.pack(pady=10)

        restart_button = ttk.Button(
            controls_frame,
            text="Restart",
            command=self.restart_game
        )
        restart_button.pack(side="left", padx=10)

        menu_button = ttk.Button(
            controls_frame,
            text="Main Menu",
            command=self.go_to_menu
        )
        menu_button.pack(side="left", padx=10)
        
        self.create_board()

    def create_board(self):
        settings = get_difficulty_settings(
            self.game_engine.difficulty
        )

        rows = settings["rows"]
        columns = settings["columns"]

        for index in range(rows * columns):
            button = ttk.Button(
                self.board_frame,
                text="?",
                width=8,
                command=lambda i=index: self.on_card_click(i)
            )

            button.grid(
                row=index // columns,
                column=index % columns,
                padx=5,
                pady=5,
                ipady=15
            )

            self.card_buttons.append(button)

    def on_card_click(self, index):
        result = self.game_engine.select_card(index)

        if result.name == "MISMATCH":
            self.update_board()

            self.mismatch_after_id = self.after(
                1000,
                self.hide_mismatch
            )

        elif result.name in ("FIRST_CARD", "MATCH"):
            self.update_board()

        self.update_stats()

        if self.game_engine.is_game_over:
            from gui.results_screen import ResultsScreen

            self.controller.show_screen(
                ResultsScreen,
                player_name=self.player_name,
                game_engine=self.game_engine
            )
            return

        if (
            self.game_engine.start_time is not None
            and self.timer_after_id is None
            and not self.game_engine.is_game_over
        ):
            self.update_timer()

    def update_board(self):
        for index, card in enumerate(self.game_engine.board.cards):

            if card.state == CardState.HIDDEN:
                self.card_buttons[index].config(
                    text="?",
                    state="normal"
                )

            elif card.state == CardState.REVEALED:
                self.card_buttons[index].config(
                    text=str(card.value),
                    state="disabled"
                )

            elif card.state == CardState.MATCHED:
                self.card_buttons[index].config(
                    text=str(card.value),
                    state="disabled"
                )

    def hide_mismatch(self):
        self.game_engine.hide_mismatched_cards()
        self.mismatch_after_id = None
        self.update_board()
        self.update_stats()


    def update_stats(self):
        engine = self.game_engine

        elapsed = engine.get_elapsed_time()
        minutes = elapsed // 60
        seconds = elapsed % 60

        total_pairs = len(engine.board.cards) // 2
        remaining = total_pairs - engine.matched_pairs

        values = {
            "Time": f"{minutes:02}:{seconds:02}",
            "Attempts": str(engine.attempts),
            "Matched Pairs": (
                f"{engine.matched_pairs} / {total_pairs}"
            ),
            "Remaining Pairs": str(remaining),
            "Score": f"{engine.get_current_score():.1f}"
        }

        for name, value in values.items():
            self.stats_vars[name].config(
                text=f"{name}: {value}"
            )

    def update_timer(self):
        self.timer_after_id = None

        self.update_stats()

        if not self.game_engine.is_game_over:
            self.timer_after_id = self.after(
                1000,
                self.update_timer
            )
    def restart_game(self):
        from game.game_factory import create_game

        new_engine = create_game(self.game_engine.difficulty)

        self.controller.show_screen(
            GameScreen,
            player_name=self.player_name,
            game_engine=new_engine
        )
    def go_to_menu(self):
        from gui.menu_screen import MenuScreen

        self.controller.show_screen(MenuScreen)
    def destroy(self):
            if self.mismatch_after_id is not None:
                self.after_cancel(self.mismatch_after_id)
                self.mismatch_after_id = None
    
            if self.timer_after_id is not None:
                self.after_cancel(self.timer_after_id)
                self.timer_after_id = None
    
            super().destroy()
