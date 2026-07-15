# Snake Game

A Python-based Snake game built with `turtle` and object-oriented design for clean structure, responsive controls, and replay-ready score tracking.

## Features

- Architected with object-oriented programming to separate game logic into `Snake`, `Food`, and `Scoreboard` classes for easier maintenance and expansion.
- Implemented collision detection for wall boundaries, self-collision, and food consumption using Python Turtle graphics.
- Engineered a persistent scoreboard with game state reset and replay functionality.
- Designed responsive keyboard controls with direction validation to prevent invalid moves and improve gameplay.

## Technologies

- Python 3
- `turtle` graphics
- Object-oriented programming

## How to Run

1. Open the project folder.
2. Run `main.py` with Python 3:
   ```bash
   python main.py
   ```
3. Control the snake with the arrow keys.

## Gameplay

- Eat the blue food to grow the snake.
- Avoid colliding with the walls or the snake's own body.
- Each collision resets the game and updates the scoreboard.

## Project Structure

- `main.py` - game setup, event handling, and main loop.
- `snake.py` - snake movement, growth, and turn validation.
- `food.py` - random food placement on the game board.
- `scoreboard.py` - score tracking and game resets.
