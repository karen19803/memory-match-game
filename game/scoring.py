from game.difficulty import get_difficulty_settings


def calculate_score(pairs, attempts, elapsed_seconds, difficulty):
    if pairs < 0 or attempts < 0 or elapsed_seconds < 0:
        raise ValueError("Score inputs cannot be negative.")

    settings = get_difficulty_settings(difficulty)
    multiplier = settings["score_multiplier"]

    base_score = pairs * 100 * multiplier

    extra_attempts = max(0, attempts - pairs)

    penalties = (extra_attempts * 15) + (elapsed_seconds * 0.5)

    final_score = max(0, base_score - penalties)

    return round(final_score, 1)