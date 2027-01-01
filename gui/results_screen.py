
from tkinter import ttk

from game.game_factory import create_game
from gui.game_screen import GameScreen
from gui.menu_screen import MenuScreen
from data.score_manager import ScoreManager

class ResultsScreen(ttk.Frame):

    def __init__(self, parent, controller, player_name, game_engine):
        super().__init__(parent)

        self.controller = controller
        self.player_name = player_name
        self.game_engine = game_engine
        self.score_manager = ScoreManager()
        self.save_result()

        title = ttk.Label(
            self,
            text="Congratulations!",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(70, 25))

        score_label = ttk.Label(
            self,
            text=f"Final Score: {game_engine.final_score:.1f}",
            font=("Arial", 22, "bold")
        )
        score_label.pack(pady=15)

        elapsed = game_engine.get_elapsed_time()
        minutes = elapsed // 60
        seconds = elapsed % 60

        results = [
            ("Player", player_name),
            ("Difficulty", game_engine.difficulty.value),
            ("Attempts", game_engine.attempts),
            ("Time", f"{minutes:02}:{seconds:02}"),
            (
                "Pairs",
                f"{game_engine.matched_pairs} / "
                f"{len(game_engine.board.cards) // 2}"
            )
        ]

        for name, value in results:
            label = ttk.Label(
                self,
                text=f"{name}: {value}",
                font=("Arial", 14)
            )
            label.pack(pady=5)

        play_again_button = ttk.Button(
            self,
            text="Play Again",
            width=25,
            command=self.play_again
        )
        play_again_button.pack(pady=(30, 10))

        menu_button = ttk.Button(
            self,
            text="Main Menu",
            width=25,
            command=self.go_to_menu
        )
        menu_button.pack(pady=5)

    def play_again(self):
        new_engine = create_game(self.game_engine.difficulty)

        self.controller.show_screen(
            GameScreen,
            player_name=self.player_name,
            game_engine=new_engine
        )

    def go_to_menu(self):
        self.controller.show_screen(MenuScreen)

    def save_result(self):
        result = {
            "player_name": self.player_name,
            "difficulty": self.game_engine.difficulty.value,
            "attempts": self.game_engine.attempts,
            "completion_time": self.game_engine.get_elapsed_time(),
            "score": self.game_engine.final_score
        }

        try:
            self.score_manager.save_score(result)

            print("Game result saved successfully.")

        except (OSError, ValueError) as error:
            print(f"Could not save game result: {error}")
