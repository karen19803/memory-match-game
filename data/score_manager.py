
import json
from pathlib import Path


class ScoreManager:

    def __init__(self):
        self.file_path = Path(__file__).parent / "scores.json"

    def load_scores(self):
        if not self.file_path.exists():
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                scores = json.load(file)

            if not isinstance(scores, list):
                raise ValueError("Invalid scores file format.")

            if not all(self.validate_score(score) for score in scores):
                raise ValueError("Scores file contains invalid score records.")

            return scores

        except json.JSONDecodeError as error:
            raise ValueError("Scores file contains invalid JSON.") from error

    def save_score(self, score_data):
        if not self.validate_score(score_data):
            raise ValueError("Invalid score data.")
        
        scores = self.load_scores()
        scores.append(score_data)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(scores, file, indent=4, ensure_ascii=False)


    def get_leaderboard(self, difficulty=None):
        scores = self.load_scores()

        if difficulty is not None:
            scores = [
                score for score in scores
                if score["difficulty"] == difficulty
            ]

        sorted_scores = sorted(
            scores,
            key=lambda score: (
                -score["score"],
                score["completion_time"],
                score["attempts"]
            )
        )

        return sorted_scores

    def validate_score(self, score):
        required_fields = {
            "player_name",
            "difficulty",
            "attempts",
            "completion_time",
            "score"
        }

        if not isinstance(score, dict):
            return False

        if not required_fields.issubset(score.keys()):
            return False

        if not isinstance(score["player_name"], str) or not score["player_name"].strip():
            return False

        if score["difficulty"] not in ("Easy", "Medium", "Hard"):
            return False

        if type(score["attempts"]) is not int or score["attempts"] < 0:
            return False

        if type(score["completion_time"]) is not int or score["completion_time"] < 0:
            return False

        if type(score["score"]) not in (int, float) or score["score"] < 0:
            return False

        return True
