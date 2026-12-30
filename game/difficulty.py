from enum import Enum


class Difficulty(Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


DIFFICULTY_SETTINGS = {
    Difficulty.EASY: {
        "rows": 3,
        "columns": 4,
        "score_multiplier": 1.0
    },
    Difficulty.MEDIUM: {
        "rows": 4,
        "columns": 4,
        "score_multiplier": 1.25
    },
    Difficulty.HARD: {
        "rows": 4,
        "columns": 6,
        "score_multiplier": 1.5
    }
}


def get_difficulty_settings(difficulty):
    return DIFFICULTY_SETTINGS[difficulty].copy()