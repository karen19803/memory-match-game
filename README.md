# memory-match-game
A Python Memory Match Game built using OOP and software# Memory Match Game

A desktop Memory Match Game built with Python and Tkinter, applying Object-Oriented Programming (OOP) and software engineering principles.

## Overview

Memory Match is a card-matching game where players reveal two cards at a time and try to find matching pairs. The game tracks the player's performance and saves completed game results.

## Features

- **Three Difficulty Levels:**
  - Easy: 3 × 4 board (6 pairs)
  - Medium: 4 × 4 board (8 pairs)
  - Hard: 4 × 6 board (12 pairs)
- **Game Statistics:** Tracks attempts, matched pairs, remaining pairs, elapsed time, and score.
- **Scoring System:** Calculates scores based on difficulty, attempts, and completion time.
- **Restart:** Start a new game at the same difficulty.
- **Leaderboard:** View saved scores and filter results by difficulty.
- **Data Persistence:** Saves completed game results in a JSON file.

## Technologies Used

- Python
- Tkinter (GUI)
- JSON (Data Persistence)
- Unittest (Automated Testing)

## Project Structure

```text
memory-match-game/
│
├── data/
│   └── score_manager.py
│
├── docs/
│
├── game/
│   ├── card.py
│   ├── board.py
│   ├── difficulty.py
│   ├── game_engine.py
│   ├── game_factory.py
│   └── scoring.py
│
├── gui/
│   ├── main_window.py
│   ├── menu_screen.py
│   ├── setup_screen.py
│   ├── game_screen.py
│   ├── results_screen.py
│   └── leaderboard_screen.py
│
├── tests/
│
├── main.py
└── README.md
```

## How to Run

1. Make sure Python 3 is installed.
2. Clone the repository:

   ```bash
   git clone https://github.com/karen19803/memory-match-game.git
   ```

3. Navigate to the project directory:

   ```bash
   cd memory-match-game
   ```

4. Run the application:

   ```bash
   python main.py
   ```

## How to Play

1. Enter your player name.
2. Select a difficulty level.
3. Reveal two cards at a time.
4. Find all matching pairs.
5. Complete the game and view your final score.
6. Check the leaderboard to compare results.

## Data Storage

Completed game results are stored locally in `data/scores.json`. The file is created automatically when the first game result is saved.

